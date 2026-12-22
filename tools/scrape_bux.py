#!/usr/bin/env python3
"""
Scrape course materials (slides, notes, pages, files) from BRACU buX (Open edX).

Usage:
    # 1. Put your buX session cookie in tools/.bux_cookie (gitignored), or pass it:
    #    BUX_COOKIE="sessionid=..."  or  --cookie "sessionid=..."
    python tools/scrape_bux.py probe
    python tools/scrape_bux.py download --exclude "Lab Assignments"

The cookie file may contain:
    - just the sessionid value
    - "sessionid=abc123"
    - a full Cookie header copied from DevTools (e.g. "sessionid=...; csrftoken=...")

Output goes to: "varsity stuff/course materials/"
A manifest is saved as "_manifest.json" and a readable index as "INDEX.md".

Slides/notes in this course are mostly Google Documents/Slides/Drive PDFs embedded
in buX "google-document" blocks. This script:
  - published Google Slides -> fetches the published page, extracts each slide's
    SVG and prints them to a clean PDF with headless Chrome
  - published Google Docs -> prints to PDF with headless Chrome
  - Google Drive PDFs -> downloads directly
  - Google Sheets -> exports as .xlsx
  - Drive folders -> lists contents in the Markdown note
  - buX video blocks -> extracts YouTube video IDs/links
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path
from typing import Any

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as to_markdown

ROOT = Path(__file__).resolve().parent.parent
LMS = os.environ.get("BUX_LMS", "https://bux-home.bracu.ac.bd").rstrip("/")
COURSE_ID = os.environ.get("BUX_COURSE_ID", "course-v1:buX+CSE110+2026_Fall")
USERNAME = os.environ.get("BUX_USERNAME", "mustakim25")

OUT_DIR = ROOT / "varsity stuff" / "course materials"
CACHE_DIR = ROOT / "tools" / ".bux_cache"
COOKIE_FILE = ROOT / "tools" / ".bux_cookie"

STRUCTURAL_TYPES = {"course", "chapter", "sequential", "vertical"}
ASSET_EXTS = {
    ".pdf", ".ppt", ".pptx", ".doc", ".docx", ".xls", ".xlsx",
    ".zip", ".rar", ".7z", ".txt", ".md", ".csv", ".json", ".xml",
    ".java", ".py", ".c", ".cpp", ".h", ".ipynb", ".sql",
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp",
    ".mp3", ".wav", ".m4a", ".ogg",
}
VIDEO_EXTS = {".mp4", ".webm", ".mov", ".m4v", ".mkv", ".m3u8", ".mpd"}

GENERIC_TITLES = {
    "slide", "slides", "note", "notes", "concise note", "concise notes",
    "text", "file", "video", "videos", "lecture video", "lecture video 1",
    "lecture video 2", "lecture video 3", "lecture video 4", "lecture video 5",
    "document", "link",
}

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)

INVALID_FILENAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


# ---------------------------------------------------------------------------
# Auth / session
# ---------------------------------------------------------------------------

def load_cookie(arg: str | None = None) -> str:
    raw = arg or os.environ.get("BUX_COOKIE")
    if not raw and COOKIE_FILE.exists():
        raw = COOKIE_FILE.read_text(encoding="utf-8")
    if not raw or not raw.strip():
        sys.exit(
            "No cookie found.\n"
            f"Put your buX session cookie in: {COOKIE_FILE}\n"
            "or set the BUX_COOKIE environment variable / pass --cookie.\n"
            "It can be the raw sessionid value or a full Cookie header string."
        )
    raw = raw.strip().strip('"').strip("'")
    raw = raw.replace("\r", "").replace("\n", "")
    if raw.lower().startswith("cookie:"):
        raw = raw[7:].strip()
    if "=" not in raw:
        raw = "sessionid=" + raw
    return raw


def make_session(cookie: str) -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": USER_AGENT})
    host = urllib.parse.urlparse(LMS).hostname or ""
    for part in cookie.split(";"):
        part = part.strip()
        if not part or "=" not in part:
            continue
        name, value = part.split("=", 1)
        s.cookies.set(name.strip(), value.strip(), domain=host, path="/")
    return s


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def safe_name(name: str, fallback: str = "untitled", max_len: int = 120) -> str:
    name = re.sub(r"\s+", " ", (name or "").strip())
    name = INVALID_FILENAME_CHARS.sub(" ", name)
    name = re.sub(r"\s+", " ", name).strip(" .")
    if not name:
        name = fallback
    return name[:max_len].rstrip(" .")


def cache_path(url: str, ext: str = ".txt") -> Path:
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    return CACHE_DIR / (digest + ext)


def get_cached(session: requests.Session, url: str, *, params: dict | None = None,
               cache: bool = True, timeout: int = 60) -> requests.Response:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key_url = url + ("?" + urllib.parse.urlencode(params) if params else "")
    cpath = cache_path(key_url, ".json" if "api/" in url else ".html")
    meta_path = cpath.with_suffix(cpath.suffix + ".meta.json")
    if cache and cpath.exists() and meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if meta.get("status") == 200:
            r = requests.Response()
            r.status_code = 200
            r._content = cpath.read_bytes()  # type: ignore[attr-defined]
            r.headers.update(meta.get("headers", {}))
            r.url = key_url
            return r

    r = session.get(url, params=params, timeout=timeout)
    if cache and r.status_code == 200:
        cpath.write_bytes(r.content)
        meta_path.write_text(
            json.dumps({"status": r.status_code, "headers": dict(r.headers)}, indent=2),
            encoding="utf-8",
        )
    return r


def fetch_plain(url: str, *, cache_name: str | None = None, timeout: int = 60) -> requests.Response:
    """GET a public (non-buX) URL without any buX cookies."""
    if cache_name:
        cpath = CACHE_DIR / cache_name
        if cpath.exists():
            r = requests.Response()
            r.status_code = 200
            r._content = cpath.read_bytes()
            r.url = url
            return r
    r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
    if cache_name and r.status_code == 200:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cpath.write_bytes(r.content)
    return r


def is_asset_url(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    path = urllib.parse.unquote(parsed.path)
    if "/asset-v1:" in path or "/static/" in path:
        return True
    ext = Path(path).suffix.lower()
    return ext in ASSET_EXTS or ext in VIDEO_EXTS


def filename_from_disposition(cd: str | None) -> str | None:
    if not cd:
        return None
    m = re.search(r"filename\*?=(?:UTF-8'')?\"?([^\";]+)\"?", cd, re.I)
    if m:
        return safe_name(urllib.parse.unquote(m.group(1)))
    return None


def asset_filename(url: str, content_disposition: str | None = None) -> str:
    fname = filename_from_disposition(content_disposition)
    if fname:
        return fname
    path = urllib.parse.unquote(urllib.parse.urlparse(url).path)
    base = Path(path).name
    m = re.search(r"\+type@asset\+block@(.+)$", base)
    if m:
        base = m.group(1)
    base = re.sub(r"^(asset|static)[-_]", "", base)
    return safe_name(base or "download")


def rel_link(path: str) -> str:
    return urllib.parse.quote(path.replace("\\", "/"), safe="/")


def unique_path(directory: Path, filename: str) -> Path:
    return directory / filename


# ---------------------------------------------------------------------------
# Chrome headless PDF printing
# ---------------------------------------------------------------------------

def find_chrome() -> str:
    env = os.environ.get("CHROME_PATH")
    if env and Path(env).exists():
        return env
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable",
        "/usr/bin/chromium", "/usr/bin/chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    sys.exit("Chrome/Edge not found. Set CHROME_PATH to chrome.exe and rerun.")


def print_to_pdf(target_url: str, pdf_path: Path, *, timeout: int = 180) -> bool:
    chrome = find_chrome()
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    if pdf_path.exists() and pdf_path.stat().st_size > 1000:
        return True
    with tempfile.TemporaryDirectory(prefix="bux_chrome_") as profile_dir:
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-extensions",
            "--no-first-run",
            "--no-pdf-header-footer",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=20000",
            f"--user-data-dir={profile_dir}",
            f"--print-to-pdf={pdf_path}",
            target_url,
        ]
        try:
            subprocess.run(cmd, timeout=timeout, capture_output=True, check=False)
        except subprocess.TimeoutExpired:
            return False
    return pdf_path.exists() and pdf_path.stat().st_size > 1000


# ---------------------------------------------------------------------------
# Google Docs / Slides / Drive
# ---------------------------------------------------------------------------

def js_unescape(s: str) -> str:
    def repl(m: re.Match) -> str:
        g = m.group(1)
        if g.startswith("x"):
            return chr(int(g[1:], 16))
        if g.startswith("u"):
            return chr(int(g[1:], 16))
        return {
            "n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f", "v": "\v", "0": "\0",
        }.get(g, g)

    return re.sub(r"\\(x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|.)", repl, s)


def fetch_image_data_uri(url: str) -> str | None:
    """Download an image and return it as a data: URI (cached on disk)."""
    try:
        img_dir = CACHE_DIR / "images"
        img_dir.mkdir(parents=True, exist_ok=True)
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()
        ctype = "image/png"
        data: bytes | None = None
        for ext in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"):
            cpath = img_dir / (key + ext)
            if cpath.exists():
                data = cpath.read_bytes()
                ctype = {
                    ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                    ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml",
                }[ext]
                break
        if data is None:
            r = requests.get(
                url,
                headers={"User-Agent": USER_AGENT, "Referer": "https://docs.google.com/"},
                timeout=30,
            )
            if r.status_code != 200 or not r.content:
                return None
            data = r.content
            ctype = r.headers.get("Content-Type", "image/png").split(";")[0].strip()
            ext = {
                "image/png": ".png", "image/jpeg": ".jpg", "image/jpg": ".jpg",
                "image/gif": ".gif", "image/webp": ".webp", "image/svg+xml": ".svg",
            }.get(ctype, ".png")
            (img_dir / (key + ext)).write_bytes(data)
        b64 = base64.b64encode(data).decode("ascii")
        return f"data:{ctype};base64,{b64}"
    except Exception:  # noqa: BLE001
        return None


def inline_svg_images(svg: str) -> str:
    def repl(m: re.Match) -> str:
        attr, url = m.group(1), html_lib.unescape(m.group(2))
        data_uri = fetch_image_data_uri(url)
        if data_uri:
            return f'{attr}="{data_uri}"'
        return m.group(0)

    return re.sub(r'(xlink:href|href)="(https?://[^"]+)"', repl, svg)


def download_google_slides(pub_id: str, dest_pdf: Path) -> bool:
    """Render a published Google Slides deck (2PACX-... id) to PDF."""
    pub_url = (
        f"https://docs.google.com/presentation/d/e/{pub_id}/pub"
        "?start=false&loop=false&delayms=3000"
    )
    r = fetch_plain(pub_url, cache_name=f"google_slide_{pub_id}.html")
    if r.status_code == 200:
        matches = re.findall(r"SK_svgData\s*=\s*'((?:\\.|[^'\\])*)'", r.text, re.S)
        if not matches:
            matches = re.findall(r'SK_svgData\s*=\s*"((?:\\.|[^"\\])*)"', r.text, re.S)
        if matches:
            svgs = [inline_svg_images(js_unescape(m)) for m in matches]
            parts = [
                "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
                "@page{size:960px 540px;margin:0}"
                "html,body{margin:0;padding:0}"
                ".slide{width:960px;height:540px;page-break-after:always;overflow:hidden;"
                "background:#fff}"
                ".slide:last-child{page-break-after:auto}"
                "svg{width:960px;height:540px;display:block}"
                "</style></head><body>"
            ]
            for s in svgs:
                parts.append("<div class='slide'>" + s + "</div>")
            parts.append("</body></html>")
            with tempfile.TemporaryDirectory(prefix="bux_slides_") as td:
                html_path = Path(td) / "slides.html"
                html_path.write_text("".join(parts), encoding="utf-8")
                if print_to_pdf(html_path.resolve().as_uri(), dest_pdf):
                    return True
    # Fallback: print the published viewer URL directly
    return print_to_pdf(pub_url, dest_pdf)


def download_google_doc_pub(pub_id: str, dest_pdf: Path) -> bool:
    url = f"https://docs.google.com/document/d/e/{pub_id}/pub?embedded=true"
    return print_to_pdf(url, dest_pdf)


def download_google_drive_file(file_id: str, dest_dir: Path, base: str) -> Path | None:
    url = f"https://drive.google.com/uc?export=download&id={file_id}"
    try:
        with requests.get(url, headers={"User-Agent": USER_AGENT}, stream=True, timeout=180) as r:
            if r.status_code != 200:
                return None
            ctype = r.headers.get("Content-Type", "")
            fname = filename_from_disposition(r.headers.get("Content-Disposition"))
            if not fname:
                ext = ".pdf" if "pdf" in ctype else ""
                fname = safe_name(base) + ext
            dest_dir.mkdir(parents=True, exist_ok=True)
            existing = dest_dir / fname
            if existing.exists() and existing.stat().st_size > 200:
                return existing
            dest = unique_path(dest_dir, fname)
            with dest.open("wb") as f:
                for chunk in r.iter_content(64 * 1024):
                    if chunk:
                        f.write(chunk)
            if dest.stat().st_size < 200:
                dest.unlink(missing_ok=True)
                return None
            # Reject HTML error pages
            head = dest.read_bytes()[:200].lstrip().lower()
            if head.startswith(b"<!doctype html") or head.startswith(b"<html"):
                dest.unlink(missing_ok=True)
                return None
            return dest
    except Exception:  # noqa: BLE001
        return None


def download_google_export(kind: str, file_id: str, dest_dir: Path, base: str,
                           fmt: str) -> Path | None:
    """kind: 'spreadsheets' | 'document' | 'presentation'."""
    url = f"https://docs.google.com/{kind}/d/{file_id}/export?format={fmt}"
    ext_map = {
        "xlsx": ".xlsx", "csv": ".csv", "pdf": ".pdf", "docx": ".docx", "pptx": ".pptx",
    }
    ext = ext_map.get(fmt, "." + fmt)
    try:
        with requests.get(url, headers={"User-Agent": USER_AGENT}, stream=True,
                          timeout=180, allow_redirects=True) as r:
            if r.status_code != 200:
                return None
            ctype = r.headers.get("Content-Type", "")
            if "text/html" in ctype:
                return None
            fname = filename_from_disposition(r.headers.get("Content-Disposition"))
            if not fname:
                fname = safe_name(base) + ext
            dest_dir.mkdir(parents=True, exist_ok=True)
            existing = dest_dir / fname
            if existing.exists() and existing.stat().st_size > 200:
                return existing
            dest = unique_path(dest_dir, fname)
            with dest.open("wb") as f:
                for chunk in r.iter_content(64 * 1024):
                    if chunk:
                        f.write(chunk)
            if dest.stat().st_size < 200:
                dest.unlink(missing_ok=True)
                return None
            return dest
    except Exception:  # noqa: BLE001
        return None


def fetch_youtube_title(video_id: str) -> str | None:
    """Look up a YouTube video title via oEmbed (cached)."""
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cpath = CACHE_DIR / f"youtube_{video_id}.json"
        if cpath.exists():
            data = json.loads(cpath.read_text(encoding="utf-8"))
            return data.get("title")
        r = requests.get(
            "https://www.youtube.com/oembed",
            params={"url": f"https://www.youtube.com/watch?v={video_id}", "format": "json"},
            headers={"User-Agent": USER_AGENT},
            timeout=20,
        )
        if r.status_code != 200:
            return None
        data = r.json()
        cpath.write_text(json.dumps(data), encoding="utf-8")
        return data.get("title")
    except Exception:  # noqa: BLE001
        return None


def list_drive_folder(folder_id: str) -> list[tuple[str, str]]:
    url = f"https://drive.google.com/embeddedfolderview?id={folder_id}#list"
    try:
        r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=60)
        if r.status_code != 200:
            return []
        soup = BeautifulSoup(r.text, "html.parser")
        entries: list[tuple[str, str]] = []
        for e in soup.select(".flip-entry"):
            title_el = e.select_one(".flip-entry-title")
            a = e.select_one("a[href]")
            if title_el:
                entries.append((title_el.get_text(strip=True), a["href"] if a else ""))
        return entries
    except Exception:  # noqa: BLE001
        return []


# ---------------------------------------------------------------------------
# API fetching
# ---------------------------------------------------------------------------

def check_auth(session: requests.Session) -> dict:
    url = f"{LMS}/api/course_home/outline/{COURSE_ID}"
    r = session.get(url, timeout=30)
    if r.status_code != 200 or not r.content.strip():
        sys.exit(
            f"Not authenticated (HTTP {r.status_code}, {len(r.content)} bytes from {url}).\n"
            "Your session cookie is missing/expired. Log in to buX in Chrome, copy a fresh\n"
            "cookie header from DevTools, update tools/.bux_cookie, and run again."
        )
    try:
        return r.json()
    except ValueError:
        sys.exit(f"Unexpected non-JSON response from {url} (HTTP {r.status_code}).")


def fetch_blocks(session: requests.Session, cache: bool) -> dict:
    url = f"{LMS}/api/courses/v2/blocks/"
    params = {
        "course_id": COURSE_ID,
        "username": USERNAME,
        "depth": "all",
        "requested_fields": "children,student_view_url,student_view_data,content_type_gated",
    }
    r = get_cached(session, url, params=params, cache=cache)
    if r.status_code != 200 or not r.content.strip():
        params["depth"] = 3
        r = get_cached(session, url, params=params, cache=cache)
    if r.status_code != 200 or not r.content.strip():
        sys.exit(f"Could not fetch course blocks (HTTP {r.status_code}): {r.text[:300]}")
    data = r.json()
    if "blocks" not in data:
        sys.exit(f"Unexpected blocks response keys: {list(data)[:10]}")
    return data


def build_tree(blocks: dict, root_id: str) -> list[dict]:
    def node(block_id: str, path: list[str], path_types: list[str], seen: set[str]) -> dict:
        b = blocks[block_id]
        title = b.get("display_name") or b.get("type") or block_id
        new_path, new_types = list(path), list(path_types)
        btype = b.get("type", "")
        if btype in STRUCTURAL_TYPES and btype != "course":
            if not new_path or new_path[-1] != title:
                new_path.append(title)
                new_types.append(btype)
        children = []
        for cid in b.get("children") or []:
            if cid in blocks and cid not in seen:
                seen.add(cid)
                children.append(node(cid, new_path, new_types, seen))
        return {"block": b, "path": new_path, "path_types": new_types, "children": children}

    root = blocks.get(root_id)
    if not root:
        sys.exit(f"Root block {root_id} not in blocks map")
    seen = {root_id}
    result = []
    for cid in root.get("children") or []:
        if cid in blocks:
            seen.add(cid)
            result.append(node(cid, [], [], seen))
    return result


def iter_leaves(tree: list[dict]):
    for n in tree:
        if not n["children"]:
            if n["block"].get("type") not in STRUCTURAL_TYPES:
                yield n
        else:
            yield from iter_leaves(n["children"])


# ---------------------------------------------------------------------------
# XBlock HTML processing
# ---------------------------------------------------------------------------

def xblock_view_url(block: dict) -> str:
    base = block.get("student_view_url")
    if not base:
        usage_key = block["id"]
        base = f"{LMS}/xblock/{usage_key}"
    if not base.startswith("http"):
        base = urllib.parse.urljoin(LMS + "/", base)
    parsed = urllib.parse.urlparse(base)
    query = urllib.parse.parse_qs(parsed.query)
    query.update({
        "show_title": ["0"],
        "show_bookmark_button": ["0"],
        "recheck_access": ["1"],
        "view": ["student_view"],
    })
    return urllib.parse.urlunparse(parsed._replace(query=urllib.parse.urlencode(query, doseq=True)))


def extract_urls(soup: BeautifulSoup, base_url: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    selectors = [
        ("a", "href"), ("iframe", "src"), ("embed", "src"), ("object", "data"),
        ("img", "src"), ("source", "src"), ("video", "src"), ("audio", "src"),
        ("track", "src"),
    ]
    for tag_name, attr in selectors:
        for tag in soup.find_all(tag_name):
            val = (tag.get(attr) or "").strip()
            if not val or val.startswith(("data:", "javascript:", "mailto:", "#")):
                continue
            url = urllib.parse.urljoin(base_url, val)
            found.append((f"{tag_name}:{attr}", url))
    return found


def clean_soup_for_markdown(soup: BeautifulSoup) -> BeautifulSoup:
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    return soup


def html_to_markdown(html_text: str, base_url: str) -> tuple[str, list[tuple[str, str]]]:
    soup = BeautifulSoup(html_text, "html.parser")
    content = (
        soup.select_one(".xblock-student_view")
        or soup.select_one("#main")
        or soup
    )
    links = extract_urls(content, base_url)
    clean_soup_for_markdown(content)
    text = to_markdown(str(content), heading_style="ATX", bullets="-")
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text, links


def pad_module_title(title: str) -> str:
    return re.sub(r"^Module\s+(\d+)\b", lambda m: f"Module {int(m.group(1)):02d}", title)


def unit_directory(path: list[str], path_types: list[str]) -> Path:
    chapter = next((t for t, ty in zip(path, path_types) if ty == "chapter"), None)
    seq = next((t for t, ty in reversed(list(zip(path, path_types))) if ty == "sequential"), None)
    parts = [p for p in (chapter, seq) if p]
    if not parts:
        parts = path[:1] or ["Untitled"]
    parts = [pad_module_title(p) for p in parts]
    return OUT_DIR.joinpath(*[safe_name(p) for p in parts])


def unit_basename(path: list[str], path_types: list[str], title: str) -> str:
    vertical = next((t for t, ty in reversed(list(zip(path, path_types))) if ty == "vertical"), None)
    seq = next((t for t, ty in reversed(list(zip(path, path_types))) if ty == "sequential"), None)
    leaf = title or ""
    leaf_l = leaf.lower().strip()
    if leaf_l and leaf_l not in GENERIC_TITLES and leaf_l != (seq or "").lower():
        base = leaf
    elif vertical and vertical.lower() != (seq or "").lower():
        base = vertical
    elif seq:
        base = seq
    else:
        base = leaf or vertical or "untitled"
    return safe_name(base)


# ---------------------------------------------------------------------------
# Main scraper
# ---------------------------------------------------------------------------

class Scraper:
    def __init__(self, session: requests.Session, *, cache: bool = True,
                 include_video: bool = False, exclude: list[str] | None = None):
        self.s = session
        self.cache = cache
        self.include_video = include_video
        self.exclude = [e.lower() for e in (exclude or [])]
        self.manifest: dict[str, Any] = {"course_id": COURSE_ID, "units": [], "assets": []}
        self.downloaded: dict[str, Path] = {}
        self.failures: list[dict] = []

    # -- generic asset download (same-site or external direct files) --------
    def download_asset(self, url: str, dest_dir: Path, unit_title: str,
                       referer: str | None = None) -> Path | None:
        if url in self.downloaded and self.downloaded[url].exists():
            return self.downloaded[url]
        parsed = urllib.parse.urlparse(url)
        ext = Path(urllib.parse.unquote(parsed.path)).suffix.lower()
        if ext in VIDEO_EXTS and not self.include_video:
            return None
        try:
            headers = {"User-Agent": USER_AGENT}
            if referer:
                headers["Referer"] = referer
            r = self.s.get(url, stream=True, timeout=120, headers=headers)
            if r.status_code != 200:
                self.failures.append({"url": url, "status": r.status_code})
                return None
            ctype = r.headers.get("Content-Type", "")
            if "text/html" in ctype and ext not in {".html", ".htm"}:
                self.failures.append({"url": url, "status": r.status_code, "note": f"got {ctype}"})
                r.close()
                return None
            filename = asset_filename(url, r.headers.get("Content-Disposition"))
            dest_dir.mkdir(parents=True, exist_ok=True)
            dest = unique_path(dest_dir, filename)
            with dest.open("wb") as f:
                for chunk in r.iter_content(64 * 1024):
                    if chunk:
                        f.write(chunk)
            r.close()
            self.downloaded[url] = dest
            self.manifest["assets"].append({
                "url": url,
                "local": str(dest.relative_to(OUT_DIR)),
                "bytes": dest.stat().st_size,
                "unit": unit_title,
            })
            print(f"    + {dest.name} ({dest.stat().st_size:,} bytes)")
            return dest
        except Exception as exc:  # noqa: BLE001
            self.failures.append({"url": url, "error": str(exc)})
            return None

    # -- Google links --------------------------------------------------------
    def handle_google_url(self, url: str, dest_dir: Path, base: str, record: dict,
                          attr: str = "") -> Path | None:
        """Download/export Google Docs/Slides/Sheets/Drive links. Returns local path."""
        if url in self.downloaded and self.downloaded[url].exists():
            cached = self.downloaded[url]
            if cached.parent == dest_dir:
                return cached
            # Same Google file is reused by another module: don't duplicate the
            # binary. Write a small pointer note linking to the original copy.
            dest_dir.mkdir(parents=True, exist_ok=True)
            pointer_base = cached.stem if cached.suffix.lower() != ".md" else base
            pointer = unique_path(dest_dir, safe_name(pointer_base) + ".md")
            rel = os.path.relpath(cached, dest_dir).replace("\\", "/")
            shared_from = cached.parent.relative_to(OUT_DIR).as_posix()
            pointer.write_text(
                f"# {pointer_base}\n\n"
                f"This material is shared with `{shared_from}`.\n\n"
                f"See: [{cached.name}]({urllib.parse.quote(rel, safe='/')})\n",
                encoding="utf-8",
            )
            print(f"    -> {pointer.relative_to(OUT_DIR)} (shared with {shared_from})")
            return pointer

        # Published Google Slides
        m = re.search(r"docs\.google\.com/presentation/d/e/([^/?#]+)", url)
        if m:
            dest = unique_path(dest_dir, base + ".pdf")
            if download_google_slides(m.group(1), dest):
                self.downloaded[url] = dest
                self.manifest["assets"].append({
                    "url": url, "local": str(dest.relative_to(OUT_DIR)),
                    "bytes": dest.stat().st_size, "unit": base,
                })
                print(f"    + {dest.name} ({dest.stat().st_size:,} bytes) [Google Slides -> PDF]")
                return dest
            self.failures.append({"url": url, "note": "slides render failed"})
            return None

        # Published Google Doc
        m = re.search(r"docs\.google\.com/document/d/e/([^/?#]+)", url)
        if m:
            dest = unique_path(dest_dir, base + ".pdf")
            if download_google_doc_pub(m.group(1), dest):
                self.downloaded[url] = dest
                self.manifest["assets"].append({
                    "url": url, "local": str(dest.relative_to(OUT_DIR)),
                    "bytes": dest.stat().st_size, "unit": base,
                })
                print(f"    + {dest.name} ({dest.stat().st_size:,} bytes) [Google Doc -> PDF]")
                return dest
            self.failures.append({"url": url, "note": "doc render failed"})
            return None

        # Drive file (also docs.google.com/file/d/...)
        m = re.search(r"(?:drive|docs)\.google\.com/file/d/([^/?#]+)", url)
        if m:
            dest = download_google_drive_file(m.group(1), dest_dir, base)
            if dest:
                self.downloaded[url] = dest
                self.manifest["assets"].append({
                    "url": url, "local": str(dest.relative_to(OUT_DIR)),
                    "bytes": dest.stat().st_size, "unit": base,
                })
                print(f"    + {dest.name} ({dest.stat().st_size:,} bytes) [Google Drive file]")
                return dest
            self.failures.append({"url": url, "note": "drive file download failed"})
            return None

        # Google Sheet -> xlsx
        m = re.search(r"docs\.google\.com/spreadsheets/d/([^/?#]+)", url)
        if m:
            dest = download_google_export("spreadsheets", m.group(1), dest_dir, base, "xlsx")
            if dest:
                self.downloaded[url] = dest
                self.manifest["assets"].append({
                    "url": url, "local": str(dest.relative_to(OUT_DIR)),
                    "bytes": dest.stat().st_size, "unit": base,
                })
                print(f"    + {dest.name} ({dest.stat().st_size:,} bytes) [Google Sheet -> xlsx]")
                return dest
            self.failures.append({"url": url, "note": "sheet export failed"})
            return None

        # Regular Google Doc (shared link) -> PDF
        m = re.search(r"docs\.google\.com/document/d/([^/?#]+)", url)
        if m and "/d/e/" not in url:
            dest = download_google_export("document", m.group(1), dest_dir, base, "pdf")
            if dest:
                self.downloaded[url] = dest
                self.manifest["assets"].append({
                    "url": url, "local": str(dest.relative_to(OUT_DIR)),
                    "bytes": dest.stat().st_size, "unit": base,
                })
                print(f"    + {dest.name} ({dest.stat().st_size:,} bytes) [Google Doc export]")
                return dest
            self.failures.append({"url": url, "note": "doc export failed (not public?)"})
            return None

        # Regular Google Slides (shared link) -> PDF
        m = re.search(r"docs\.google\.com/presentation/d/([^/?#]+)", url)
        if m and "/d/e/" not in url:
            dest = download_google_export("presentation", m.group(1), dest_dir, base, "pdf")
            if dest:
                self.downloaded[url] = dest
                self.manifest["assets"].append({
                    "url": url, "local": str(dest.relative_to(OUT_DIR)),
                    "bytes": dest.stat().st_size, "unit": base,
                })
                print(f"    + {dest.name} ({dest.stat().st_size:,} bytes) [Google Slides export]")
                return dest
            self.failures.append({"url": url, "note": "slides export failed (not public?)"})
            return None

        # Drive folder -> list contents
        m = re.search(r"drive\.google\.com/drive/folders/([^/?#]+)", url)
        if m:
            entries = list_drive_folder(m.group(1))
            if entries:
                record.setdefault("folder_listings", []).append({
                    "folder_url": url,
                    "entries": [{"title": t, "url": u} for t, u in entries],
                })
                print(f"    + folder listing ({len(entries)} entries)")
            return None

        return None

    # -- leaf processing -----------------------------------------------------
    def process_leaf(self, leaf: dict) -> None:
        block = leaf["block"]
        path = leaf["path"] or ["Untitled"]
        path_types = leaf.get("path_types") or []
        if any(ex in "/".join(path).lower() for ex in self.exclude):
            return
        btype = block.get("type", "unknown")
        title = block.get("display_name") or block.get("id", "Untitled")
        unit_dir = unit_directory(path, path_types)
        base = unit_basename(path, path_types, title)

        record: dict[str, Any] = {
            "id": block.get("id"),
            "type": btype,
            "title": title,
            "path": path,
            "base": base,
            "files": [],
            "links": [],
            "videos": [],
        }

        if btype == "video":
            self.process_video(block, unit_dir, title, base, record)
            self.manifest["units"].append(record)
            return

        view_url = xblock_view_url(block)
        try:
            r = get_cached(self.s, view_url, cache=self.cache)
        except Exception as exc:  # noqa: BLE001
            self.failures.append({"url": view_url, "error": str(exc)})
            return
        if r.status_code != 200:
            self.failures.append({"url": view_url, "status": r.status_code})
            return

        html_text = r.text

        # google-document blocks: the xblock HTML wraps an iframe to Google
        if btype == "google-document":
            soup = BeautifulSoup(html_text, "html.parser")
            iframe = soup.select_one(".xblock-student_view iframe") or soup.find("iframe")
            src = iframe.get("src") if iframe else None
            if src:
                src = urllib.parse.urljoin(view_url, src)
                dest = self.handle_google_url(src, unit_dir, base, record, attr="iframe:src")
                if dest:
                    record["files"].append(str(dest.relative_to(OUT_DIR)))
                    record["links"].append({"attr": "source", "url": src})
                    self.manifest["units"].append(record)
                    print(f"  - {base} [{btype}] -> {dest.relative_to(OUT_DIR)}")
                    return
            # fallback: save markdown with iframe link
            self.write_markdown_unit(unit_dir, base, title, block, html_text, view_url, record)
            self.manifest["units"].append(record)
            return

        self.write_markdown_unit(unit_dir, base, title, block, html_text, view_url, record)
        self.manifest["units"].append(record)

    def write_markdown_unit(self, unit_dir: Path, base: str, title: str, block: dict,
                            html_text: str, view_url: str, record: dict) -> None:
        unit_dir.mkdir(parents=True, exist_ok=True)
        md_text, links = html_to_markdown(html_text, view_url)
        lms_host = urllib.parse.urlparse(LMS).hostname or ""
        extra_lines: list[str] = []

        for attr, url in links:
            host = urllib.parse.urlparse(url).hostname or ""
            ext = Path(urllib.parse.unquote(urllib.parse.urlparse(url).path)).suffix.lower()

            if host == lms_host and (is_asset_url(url) or "/asset-v1:" in url or "/static/" in url):
                if ext in VIDEO_EXTS and not self.include_video:
                    if url not in record["videos"]:
                        record["videos"].append(url)
                    continue
                dest = self.download_asset(url, unit_dir, base, referer=view_url)
                if dest:
                    record["files"].append(str(dest.relative_to(OUT_DIR)))
                    rel = os.path.relpath(dest, unit_dir).replace("\\", "/")
                    md_text = md_text.replace(f"]({url})", f"]({urllib.parse.quote(rel)})")
                continue

            if "google.com" in host or "googleusercontent.com" in host:
                before_folders = len(record.get("folder_listings", []))
                dest = self.handle_google_url(url, unit_dir, base, record, attr=attr)
                if dest:
                    record["files"].append(str(dest.relative_to(OUT_DIR)))
                    rel = os.path.relpath(dest, unit_dir).replace("\\", "/")
                    md_text = md_text.replace(f"]({url})", f"]({urllib.parse.quote(rel)})")
                if len(record.get("folder_listings", [])) > before_folders:
                    listing = record["folder_listings"][-1]
                    extra_lines += ["", "### Folder contents", ""]
                    for ent in listing["entries"]:
                        if ent["url"]:
                            extra_lines.append(f"- [{ent['title']}]({ent['url']})")
                        else:
                            extra_lines.append(f"- {ent['title']}")
                if url not in [l["url"] for l in record["links"]]:
                    record["links"].append({"attr": attr, "url": url})
                continue

            if ext in ASSET_EXTS and ext not in VIDEO_EXTS:
                dest = self.download_asset(url, unit_dir, base, referer=view_url)
                if dest:
                    record["files"].append(str(dest.relative_to(OUT_DIR)))
                    rel = os.path.relpath(dest, unit_dir).replace("\\", "/")
                    md_text = md_text.replace(f"]({url})", f"]({urllib.parse.quote(rel)})")
                    continue

            if ext in VIDEO_EXTS:
                if url not in record["videos"]:
                    record["videos"].append(url)
            if url not in [l["url"] for l in record["links"]]:
                record["links"].append({"attr": attr, "url": url})

        md_path = unique_path(unit_dir, base + ".md")
        header = f"# {base}\n\n"
        web_url = block.get("lms_web_url")
        if web_url:
            header += f"> Source: {web_url}\n\n"
        downloaded_non_md = [f for f in record["files"] if not f.lower().endswith(".md")]
        if downloaded_non_md:
            header += "**Downloaded files in this folder:** " + ", ".join(
                f"`{Path(f).name}`" for f in downloaded_non_md
            ) + "\n\n"
        if md_text.strip():
            body = md_text
        else:
            body = "(This block has no readable text content.)"
        if extra_lines:
            body += "\n" + "\n".join(extra_lines)
        if record["videos"]:
            body += "\n\n## Videos\n" + "\n".join(f"- {v}" for v in record["videos"])
        md_path.write_text(header + body + "\n", encoding="utf-8")
        record["files"].append(str(md_path.relative_to(OUT_DIR)))
        print(f"  - {base} [{record['type']}] -> {md_path.relative_to(OUT_DIR)}")

    def process_video(self, block: dict, unit_dir: Path, title: str, base: str,
                      record: dict) -> None:
        view_url = xblock_view_url(block)
        videos: list[dict] = []
        try:
            r = get_cached(self.s, view_url, cache=self.cache)
            if r.status_code == 200:
                raw = html_lib.unescape(r.text)
                for m in re.finditer(r'"streams"\s*:\s*"([^"]*)"', raw):
                    for entry in m.group(1).split(","):
                        entry = entry.strip()
                        if ":" in entry:
                            quality, vid = entry.split(":", 1)
                            if vid and vid not in [v.get("youtube_id") for v in videos]:
                                videos.append({
                                    "youtube_id": vid,
                                    "quality": quality,
                                    "url": f"https://www.youtube.com/watch?v={vid}",
                                })
                for m in re.finditer(r'https?://[^"\'\\\s]+?\.(?:mp4|webm|m3u8|mpd)(?:\?[^"\'\\\s]*)?', raw):
                    u = m.group(0).replace("\\/", "/")
                    if u not in [v["url"] for v in videos]:
                        videos.append({"url": u})
                # poster image (only when downloading actual video assets)
                if self.include_video:
                    pm = re.search(r'"poster"\s*:\s*"([^"]+)"', raw)
                    if pm and pm.group(1) not in ("", "null"):
                        purl = urllib.parse.urljoin(view_url, pm.group(1).replace("\\/", "/"))
                        dest = self.download_asset(purl, unit_dir, base, referer=view_url)
                        if dest:
                            record["files"].append(str(dest.relative_to(OUT_DIR)))
        except Exception as exc:  # noqa: BLE001
            self.failures.append({"url": view_url, "error": str(exc)})

        record["videos"] = videos
        for v in videos:
            if self.include_video:
                dest = self.download_asset(v["url"], unit_dir, base, referer=view_url)
                if dest:
                    record["files"].append(str(dest.relative_to(OUT_DIR)))

        yt_title = None
        first_yt = next((v.get("youtube_id") for v in videos if v.get("youtube_id")), None)
        if first_yt:
            yt_title = fetch_youtube_title(first_yt)
        if yt_title:
            record["title"] = yt_title
        print(f"  - {yt_title or base} [video] -> link only"
              + (f" ({len(videos)} link(s))" if videos else ""))

    # -- index / manifest ----------------------------------------------------
    def write_index(self, outline: dict) -> None:
        lines = ["# CSE110 Course Materials", ""]
        lines.append(f"Scraped: {time.strftime('%Y-%m-%d %H:%M')}  ")
        lines.append(f"Course: `{COURSE_ID}`  ")
        lines.append("")
        current_dir = None
        video_units: list[dict] = []
        for u in self.manifest["units"]:
            if u.get("type") == "video":
                video_units.append(u)
                continue
            folder = "/".join(pad_module_title(p) for p in u["path"][:-1]) or "."
            if folder != current_dir:
                lines.append("")
                lines.append(f"## {folder}")
                lines.append("")
                current_dir = folder
            md_files = [f for f in u["files"] if f.lower().endswith(".md")]
            other_files = [f for f in u["files"] if not f.lower().endswith(".md")]
            if md_files:
                rel = md_files[0]
                lines.append(f"- [{u['title']}]({rel_link(rel)}) [{u['type']}]")
                extra_files = other_files
            elif other_files:
                rel = other_files[0]
                lines.append(f"- [{u['title']}]({rel_link(rel)}) [{u['type']}]")
                extra_files = other_files[1:]
            else:
                lines.append(f"- {u['title']} [{u['type']}]")
                extra_files = []
            for f in extra_files:
                lines.append(f"  - file: [{Path(f).name}]({rel_link(f)})")
            for listing in u.get("folder_listings", []):
                for ent in listing["entries"][:10]:
                    if ent.get("url"):
                        lines.append(f"  - folder item: [{ent['title']}]({ent['url']})")

        if video_units:
            lines.append("")
            lines.append("## Lecture Videos")
            current_chapter = None
            for u in video_units:
                chapter = pad_module_title(u["path"][0]) if u.get("path") else "Videos"
                if chapter != current_chapter:
                    lines.append("")
                    lines.append(f"### {chapter}")
                    lines.append("")
                    current_chapter = chapter
                vids = u.get("videos") or []
                if vids:
                    for v in vids:
                        lines.append(f"- [{u['title']}]({v.get('url', '')})")
                else:
                    lines.append(f"- {u['title']}")
        lines.append("")
        if self.failures:
            lines.append("## Failed downloads / fetches")
            for f in self.failures:
                lines.append(f"- {f}")
            lines.append("")
        (OUT_DIR / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
        (OUT_DIR / "_manifest.json").write_text(
            json.dumps(self.manifest, indent=2, ensure_ascii=False), encoding="utf-8"
        )


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def probe(session: requests.Session, cache: bool) -> None:
    outline = check_auth(session)
    print("Authenticated. Outline keys:", list(outline.keys()))
    blocks_data = fetch_blocks(session, cache)
    blocks = blocks_data["blocks"]
    root_id = blocks_data.get("root") or COURSE_ID
    tree = build_tree(blocks, root_id)
    print(f"Blocks: {len(blocks)}, root: {root_id}")

    def show(nodes: list[dict], depth: int = 0) -> None:
        for n in nodes:
            b = n["block"]
            print("  " * depth + f"- [{b.get('type')}] {b.get('display_name')}  ({b.get('id')})")
            if n["children"]:
                show(n["children"], depth + 1)

    show(tree)
    print("\nLeaf blocks & detected URLs:")
    for leaf in iter_leaves(tree):
        b = leaf["block"]
        print(f"\n== {b.get('type')}: {' / '.join(leaf['path'])}")
        print(f"   id: {b.get('id')}")
        view_url = xblock_view_url(b)
        print(f"   view_url: {view_url}")
        try:
            r = get_cached(session, view_url, cache=cache)
            print(f"   HTTP {r.status_code}, {len(r.content)} bytes")
            if r.status_code == 200:
                _, links = html_to_markdown(r.text, view_url)
                for attr, url in links:
                    print(f"   link [{attr}] {url}")
        except Exception as exc:  # noqa: BLE001
            print(f"   ERROR: {exc}")


def download(session: requests.Session, cache: bool, include_video: bool,
             exclude: list[str], clean: bool) -> None:
    outline = check_auth(session)
    blocks_data = fetch_blocks(session, cache)
    blocks = blocks_data["blocks"]
    root_id = blocks_data.get("root") or COURSE_ID
    tree = build_tree(blocks, root_id)
    if clean and OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    scraper = Scraper(session, cache=cache, include_video=include_video, exclude=exclude)
    leaves = list(iter_leaves(tree))
    print(f"Found {len(leaves)} leaf blocks. Downloading to: {OUT_DIR}")
    for leaf in leaves:
        scraper.process_leaf(leaf)
    scraper.write_index(outline)
    print(f"\nDone. Units: {len(scraper.manifest['units'])}, "
          f"assets: {len(scraper.manifest['assets'])}, failures: {len(scraper.failures)}")
    print(f"Index: {OUT_DIR / 'INDEX.md'}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Scrape BRACU buX course materials")
    ap.add_argument("command", choices=["probe", "download"], nargs="?", default="download")
    ap.add_argument("--cookie", help="Cookie header string or sessionid value")
    ap.add_argument("--no-cache", action="store_true", help="Bypass local HTML/JSON cache")
    ap.add_argument("--videos", action="store_true", help="Download video files too")
    ap.add_argument("--exclude", action="append", default=[],
                    help="Exclude units whose path contains this text (repeatable)")
    ap.add_argument("--clean", action="store_true", help="Delete output folder before download")
    args = ap.parse_args()

    session = make_session(load_cookie(args.cookie))
    cache = not args.no_cache
    if args.command == "probe":
        probe(session, cache)
    else:
        download(session, cache, args.videos, args.exclude, args.clean)


if __name__ == "__main__":
    main()
