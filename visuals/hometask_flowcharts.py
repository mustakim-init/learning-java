"""Assignment 01 Home Tasks - Five A4 flowchart pages (print-ready).

Standard notation (Liang Figs 3.1-3.5, 5.1-5.3):
  Oval          = Terminal (START / STOP)
  Parallelogram = Input / Output
  Rectangle     = Process (assignment / formula)

Each page: A4 portrait, heading + flowchart only.
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.backends.backend_pdf import PdfPages

OUT_DIR = os.path.join(os.path.dirname(__file__), "hometask_flowcharts")
os.makedirs(OUT_DIR, exist_ok=True)

A4 = (8.27, 11.69)          # inches, portrait
XMAX, YMAX = 10.0, 14.14    # coordinate space matching A4 aspect ratio
BLACK = "#111111"

# ---------------------------------------------------------------- shapes --
def oval(ax, x, y, text, w=2.9, h=0.62):
    ax.add_patch(mpatches.Ellipse((x, y), 2 * w, 2 * h,
        facecolor="white", edgecolor=BLACK, linewidth=2.2))
    ax.text(x, y, text, ha="center", va="center",
            fontsize=15, fontweight="bold", color=BLACK)

def para(ax, x, y, text, w=3.6, h=0.62):
    skew = 0.8  # symmetric parallelogram, hexagon-free classic slant
    ax.add_patch(mpatches.Polygon(
        [[x - w + skew, y + h], [x + w + skew, y + h],
         [x + w - skew, y - h], [x - w - skew, y - h]],
        closed=True, facecolor="white", edgecolor=BLACK, linewidth=2.2))
    ax.text(x, y, text, ha="center", va="center",
            fontsize=14, fontweight="bold", color=BLACK)

def rect(ax, x, y, text, w=4.6, h=0.62):
    ax.add_patch(mpatches.Rectangle((x - w, y - h), 2 * w, 2 * h,
        facecolor="white", edgecolor=BLACK, linewidth=2.2))
    ax.text(x, y, text, ha="center", va="center",
            fontsize=14, fontweight="bold", color=BLACK)

def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=BLACK, linewidth=2.4,
                                mutation_scale=24, shrinkA=0, shrinkB=0))

# ---------------------------------------------------------------- page ----
def page(pdf, png, qno, steps):
    """steps: list of ('oval'|'para'|'rect', text) drawn top-to-bottom."""
    fig, ax = plt.subplots(figsize=A4, facecolor="white")

    ax.text(XMAX / 2, YMAX - 1.05, f"Task {qno}", ha="center", va="center",
            fontsize=20, fontweight="bold", color=BLACK)

    n = len(steps)
    top, bottom = YMAX - 3.0, 1.6
    if n > 1:
        ys = [top - i * (top - bottom) / (n - 1) for i in range(n)]
    else:
        ys = [(top + bottom) / 2]
    half = {"oval": 0.62, "para": 0.62, "rect": 0.62}
    for (kind, text), y in zip(steps, ys):
        {"oval": oval, "para": para, "rect": rect}[kind](ax, XMAX / 2, y, text)
        if y != ys[-1]:
            arrow(ax, XMAX / 2, y - half[kind], XMAX / 2, ys[ys.index(y) + 1] + half[steps[ys.index(y) + 1][0]])

    ax.set_xlim(0, XMAX)
    ax.set_ylim(0, YMAX)
    ax.axis("off")
    for attempt in range(5):
        try:
            fig.savefig(png, dpi=300, bbox_inches=None, facecolor="white")
            break
        except OSError:
            import time
            time.sleep(1)
    pdf.savefig(fig, facecolor="white")
    plt.close(fig)
    print(f"Saved {png}")

# ---------------------------------------------------------------- build ---
pdf_path = os.path.join(OUT_DIR, "Assignment01_HomeTask_Flowcharts.pdf")
with PdfPages(pdf_path) as pdf:
    page(pdf, os.path.join(OUT_DIR, "HT_Q1.png"), 1,
         [("oval", "START"),
          ("para", "Input N"),
          ("rect", "last2 = N % 100"),
          ("para", "Print last2"),
          ("oval", "STOP")])

    page(pdf, os.path.join(OUT_DIR, "HT_Q2.png"), 2,
         [("oval", "START"),
          ("para", "Input N"),
          ("rect", "first2 = N / 100"),
          ("para", "Print first2"),
          ("oval", "STOP")])

    page(pdf, os.path.join(OUT_DIR, "HT_Q3.png"), 3,
         [("oval", "START"),
          ("para", "Input a, n, d"),
          ("rect", "Tn = a + (n - 1) × d"),
          ("para", "Print Tn"),
          ("oval", "STOP")])

    page(pdf, os.path.join(OUT_DIR, "HT_Q4.png"), 4,
         [("oval", "START"),
          ("para", "Input a, c"),
          ("rect", "green = π × a × a - c × c"),
          ("para", "Print green"),
          ("oval", "STOP")])

    page(pdf, os.path.join(OUT_DIR, "HT_Q5.png"), 5,
         [("oval", "START"),
          ("para", "Input a"),
          ("rect", "r = a / 2"),
          ("rect", "red = a × a - π × r × r"),
          ("para", "Print red"),
          ("oval", "STOP")])

print(f"Saved {pdf_path}")
