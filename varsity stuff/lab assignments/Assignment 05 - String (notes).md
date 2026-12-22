# Assignment 05 - String: Home Tasks (notes)

My own notes for the Home Tasks of Assignment 05. The `.java` files inside
`Assignment 05 - Home Tasks` are the ones I submit; this file is only for
revision before the exam.

| Task | File | What it does |
|---|---|---|
| Q1 | `HomeTask1.java` | Finds the largest 2-digit number in a sentence (PIN) |
| Q2 | `HomeTask2.java` | Reverses only the vowels in a string |
| Q3 | `HomeTask3.java` | Longest cleaned spell + ASCII power level |
| Q4 | `HomeTask4.java` | Madrid / Bayern fan message analyzer |
| Q5 | `HomeTask5.java` | Length of the last word |
| Q6 | `HWTracing02.java` | Trace of `HWTracing02` (table + output below) |
| Q7 | `tracing1.java` | Trace of `tracing1` (table + output below) |

**How to run:** in a terminal inside this folder run
`javac HomeTask1.java` then `java HomeTask1`. Or open the `.java` file in DrJava and press Run.

---

## Home Task 1 - 2-Digit PIN

**Idea:** Look at every pair of side-by-side characters. If both are digits, they form a
two-digit number. `charAt(i) - '0'` converts a digit character to its numeric value
(`'0'` is 48, `'9'` is 57). Keep the biggest number found; if none is found, `pin`
stays `0`.

```java
import java.util.Scanner;

public class HomeTask1 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Message: ");
        String s = sc.nextLine();

        // 0 is the default PIN in case the sentence has no 2 digit number
        int pin = 0;

        for (int i = 0; i < s.length() - 1; i++) {
            char a = s.charAt(i);
            char b = s.charAt(i + 1);

            // a number needs two digits side by side
            if (a >= '0' && a <= '9' && b >= '0' && b <= '9') {
                int value = (a - '0') * 10 + (b - '0');

                if (value > pin) {
                    pin = value;
                }
            }
        }

        System.out.println("2-Digit PIN: " + pin);
    }
}
```

**Sample runs**

```text
Message: Class will start at 14:00. Room Number: 09B-10L
2-Digit PIN: 14
```

Pairs found: `14`, `00`, `09`, `10` -> largest is `14`.

```text
Message: There will be no class today
2-Digit PIN: 0
```

Note: every pair of consecutive digits counts as a two-digit number, so `00` is 0 and
`09` is 9 (leading zero is fine because the question says from `00` to `99`).

---

## Home Task 2 - Reverse Only the Vowels

**Idea:** Build the answer from left to right. `j` starts at the last index and
walks left, and it always stops on a vowel, so it hands us the vowels from the right
side in reverse order. If the current character is a vowel we take the one `j` stopped
on and step `j` back; otherwise the character is copied unchanged. The vowel test is
`"aeiouAEIOU".indexOf(c) >= 0`, which is `-1` when the character is not a vowel.

```java
import java.util.Scanner;

public class HomeTask2 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        String s = sc.nextLine();

        String result = "";

        // j starts from the end and walks left, it gives us the vowels in reverse order
        int j = s.length() - 1;

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);

            // indexOf gives -1 when the character is not in "aeiouAEIOU"
            if ("aeiouAEIOU".indexOf(c) >= 0) {

                // take the next vowel that comes from the right side
                while (j >= 0 && "aeiouAEIOU".indexOf(s.charAt(j)) < 0) {
                    j--;
                }

                result = result + s.charAt(j);
                j--;
            } else {
                // consonants, spaces and punctuation stay where they are
                result = result + c;
            }
        }

        System.out.println(result);
    }
}
```

**Sample runs**

```text
Brac University
Bric enivUrsaty
```

```text
AEIOU
UOIEA
```

Quick trace for `Brac University`: vowels in order are `a U i e i`; reversed they are
`i e i U a`. Putting them back at vowel positions 2, 5, 7, 9, 12 gives
`Bric enivUrsaty`.

---

## Home Task 3 - Sorting Hat: Longest Spell + Power Level

**Idea:** Read words one by one with `sc.next()` until `stop` appears, checked
with `equals`. For each word:

1. Copy only its letters into a new string (both the `a-z` and the `A-Z` range are
   kept, digits and symbols are dropped).
2. Make that string upper case with `toUpperCase()`.
3. Add up the ASCII values of its characters in a second loop. Adding a `char` to an
   `int` adds its ASCII value.

If the cleaned word is **strictly longer** than the best one so far it becomes the
largest spell and `power` is set to its score. Using `>` (not `>=`) keeps the first
spell when two spells have the same length.

```java
import java.util.Scanner;

public class HomeTask3 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Names of the spells:");

        String largest = "";
        int power = 0;

        while (sc.hasNext()) {
            String word = sc.next();

            // the ceremony ends when "stop" is whispered
            if (word.equals("stop")) {
                break;
            }

            // keep only the letters of the spell
            String clean = "";
            for (int i = 0; i < word.length(); i++) {
                char c = word.charAt(i);

                if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) {
                    clean = clean + c;
                }
            }

            clean = clean.toUpperCase();

            // power level is the sum of the ASCII values of its letters
            int score = 0;
            for (int i = 0; i < clean.length(); i++) {
                score = score + clean.charAt(i);
            }

            // strictly longer, so if two spells have the same length the first one stays
            if (clean.length() > largest.length()) {
                largest = clean;
                power = score;
            }
        }

        System.out.println("Largest Spell : " + largest);
        System.out.println("Power Level : " + power);
    }
}
```

**Sample runs**

```text
Names of the spells:
Ac##cio Lumos 99 Expe**lliarmus* 56Crucio56 stop
Largest Spell : EXPELLIARMUS
Power Level : 923
```

Cleaned words: `ACCIO` (5), `LUMOS` (5), `""` (0), `EXPELLIARMUS` (12),
`CRUCIO` (6). Longest = `EXPELLIARMUS`.
Power = 69+88+80+69+76+76+73+65+82+77+85+83 = **923**.

```text
Names of the spells:
E piskey Engorgio123 stop
Largest Spell : ENGORGIO
Power Level : 602
```

`E` (1), `PISKEY` (6), `ENGORGIO` (8). Power = 69+78+71+79+82+71+73+79 = **602**.

Note: the input can be typed on one line or several lines because `next()` treats
spaces and newlines the same way.

---

## Home Task 4 - Madrid vs Bayern Fan Message

**Idea:** Convert the message to lower case once with `toLowerCase()`, so
`Madrid`, `MADRID` and `madrid` all match. Then:

- Both team names are 6 letters long, so one loop takes the 6-character piece starting
  at every index with `substring(i, i + 6)` and compares it with `equals`.
- `contains("close")` and `contains("destroy")` answer the second part directly.

Line 1: the team mentioned more is the supporter, equal mentions give `Neutral`.
Line 2: `close` -> `Fan expect a close match`; otherwise `destroy` -> `Fan expects a
dominating victory!`; neither -> `Hard to read the fan sentiment`.

```java
import java.util.Scanner;

public class HomeTask4 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Fan Message: ");
        String s = sc.nextLine().toLowerCase();

        // madrid and bayern are both 6 letters long, so one window checks both
        int madrid = 0;
        int bayern = 0;

        for (int i = 0; i + 6 <= s.length(); i++) {
            String word = s.substring(i, i + 6);

            if (word.equals("madrid")) {
                madrid++;
            } else if (word.equals("bayern")) {
                bayern++;
            }
        }

        if (madrid > bayern) {
            System.out.println("Madrid Supporter");
        } else if (bayern > madrid) {
            System.out.println("Bayern Supporter");
        } else {
            System.out.println("Neutral");
        }

        if (s.contains("close")) {
            System.out.println("Fan expect a close match");
        } else if (s.contains("destroy")) {
            System.out.println("Fan expects a dominating victory!");
        } else {
            System.out.println("Hard to read the fan sentiment");
        }
    }
}
```

**Sample runs**

```text
Fan Message: I think Madrid will score first but Bayern has a strong squad. It will be a close one! Hala MADRID!
Madrid Supporter
Fan expect a close match
```

```text
Fan Message: Madrid has lot of stars and can win. However Bayern can be the dark horse here.
Neutral
Hard to read the fan sentiment
```

```text
Fan Message: Bayern has Kompany so they are going to destroy Madrid. Lastly Bayern is going to be the champion this time!
Bayern Supporter
Fan expects a dominating victory!
```

---

## Home Task 5 - Length of the Last Word

**Idea:** Start at the last character. The first loop walks left over the spaces at the
end of the sentence, so `i` stops on the last letter of the last word. The second loop
then counts characters until it hits the space in front of that word, and the count is
printed.

```java
import java.util.Scanner;

public class HomeTask5 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        String s = sc.nextLine();

        int i = s.length() - 1;

        // skip the spaces at the end of the sentence
        while (i >= 0 && s.charAt(i) == ' ') {
            i--;
        }

        // i is now on the last letter, so count until the space before the word
        int count = 0;
        while (i >= 0 && s.charAt(i) != ' ') {
            count++;
            i--;
        }

        System.out.println(count);
    }
}
```

**Sample runs**

```text
Hello World
5
```

```text
A Blessing in Disguise
8
```

Extra check: `"   lots   of   spaces   "` -> `6` (the word `spaces`).

---

## Home Task 6 - Trace `HWTracing02`

```java
public class HWTracing02 {
    public static void main(String[] args) {
        int test = 1;
        int j = 0, k = 100;
        while (k > 0) {
            String s = "-->" + (k - 5) + "<--";
            while (j < k) {
                test = k - j + 11;
                s = 1 + test / 3 + s + 4 + 3;
                System.out.println(s);
                j += 10;
                s = "<--" + (j - 5) + test + "-->";
            }
            k -= 10;
        }
    }
}
```

**Key observations**

- `j` is declared **outside** the outer loop and is **not reset** inside it. After the
  first inner loop, `j` reaches `100`. When `k` becomes `90`, `80`, ..., `10`, the
  condition `j < k` is `100 < k`, which is always false, so the inner loop never runs
  again. All output comes from the first outer iteration (`k = 100`).
- In `s = 1 + test / 3 + s + 4 + 3;`:
  - `test / 3` is integer division (remainder dropped).
  - `1 + test / 3` is done as integer addition first.
  - After that, `+ s` turns the whole expression into a string, so the last `+ 4 + 3`
    appends the characters `"4"` and `"3"` (it does **not** add 7).
- In `s = "<--" + (j - 5) + test + "-->";`, the values are glued together as text, so
  for `j = 10`, `test = 111` it becomes `"<--5111-->"` (`5` from `10 - 5`, then `111`).

**Tracing table - outer loop**

| Outer pass | `k` at start | `s` after line 6 | Inner loop runs? | `k` after `k -= 10` |
|---|---|---|---|---|
| 1 | 100 | `-->95<--` | yes (`j = 0 < 100`) | 90 |
| 2 | 90 | `-->85<--` | no (`j = 100`, `100 < 90` false) | 80 |
| 3 | 80 | `-->75<--` | no | 70 |
| 4 | 70 | `-->65<--` | no | 60 |
| 5 | 60 | `-->55<--` | no | 50 |
| 6 | 50 | `-->45<--` | no | 40 |
| 7 | 40 | `-->35<--` | no | 30 |
| 8 | 30 | `-->25<--` | no | 20 |
| 9 | 20 | `-->15<--` | no | 10 |
| 10 | 10 | `-->5<--` | no | 0 (loop ends) |

**Tracing table - inner loop (first outer pass, `k = 100`)**

| # | `j` before | `test = k - j + 11` | `test / 3` | `s` after line 9 / printed | `j` after `j += 10` | `s` after line 12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 111 | 37 | `38-->95<--43` | 10 | `<--5111-->` |
| 2 | 10 | 101 | 33 | `34<--5111-->43` | 20 | `<--15101-->` |
| 3 | 20 | 91 | 30 | `31<--15101-->43` | 30 | `<--2591-->` |
| 4 | 30 | 81 | 27 | `28<--2591-->43` | 40 | `<--3581-->` |
| 5 | 40 | 71 | 23 | `24<--3581-->43` | 50 | `<--4571-->` |
| 6 | 50 | 61 | 20 | `21<--4571-->43` | 60 | `<--5561-->` |
| 7 | 60 | 51 | 17 | `18<--5561-->43` | 70 | `<--6551-->` |
| 8 | 70 | 41 | 13 | `14<--6551-->43` | 80 | `<--7541-->` |
| 9 | 80 | 31 | 10 | `11<--7541-->43` | 90 | `<--8531-->` |
| 10 | 90 | 21 | 7 | `8<--8531-->43` | 100 | `<--9521-->` |

After row 10: `j = 100`, `j < k` is `100 < 100` (false), inner loop ends, `k = 90`,
and the remaining outer passes print nothing.

**Output**

```text
38-->95<--43
34<--5111-->43
31<--15101-->43
28<--2591-->43
24<--3581-->43
21<--4571-->43
18<--5561-->43
14<--6551-->43
11<--7541-->43
8<--8531-->43
```

---

## Home Task 7 - Trace `tracing1`

```java
public class tracing1 {
    public static void main(String[] args) {
        String s = "CSE110";
        int count = 0;
        for (int i = 1; i < 3; i++) {
            for (int j = 0; j < 4; j++) {
                if (j == 2) {
                    continue;
                }
                s += "-" + (i * 3.0) + ":" + (int) (j / 2.0);
                System.out.println(s);
                count++;
                if (count == 6) {
                    break;
                }
            }
            if (count == 6) {
                break;
            }
            if (i % 2 != 0) {
                s += "*";
            }
        }
    }
}
```

**Key observations**

- `i` takes values `1` and `2` (`i < 3`). `j` takes `0, 1, 2, 3` (`j < 4`).
- When `j == 2`, `continue` skips the rest of the inner body and jumps to `j++`.
  So `j = 2` prints nothing and does **not** increase `count`.
- `(i * 3.0)` is a `double`, so it prints as `3.0` (for `i = 1`) and `6.0` (for `i = 2`).
- `(int) (j / 2.0)` divides as a double and truncates to int:
  - `j = 0`: `0 / 2.0 = 0.0` -> `0`
  - `j = 1`: `1 / 2.0 = 0.5` -> `0`
  - `j = 3`: `3 / 2.0 = 1.5` -> `1`
- `s += ...` keeps adding to the same string, so every printed line contains all
  previous parts. After the `i = 1` inner loop finishes, `i % 2 != 0` is true, so `*`
  is added to `s` before the `i = 2` pass.
- When `count` reaches `6`, the `break` exits the inner loop, then the second
  `if (count == 6) break;` exits the outer loop, so the last `s += "*"` is never reached.

**Tracing table**

| `i` | `j` | `j == 2`? | Piece added to `s` | `s` after `+=` / printed | `count` | What happens next |
|---|---|---|---|---|---|---|
| 1 | 0 | no | `-3.0:0` | `CSE110-3.0:0` | 1 | `j++` |
| 1 | 1 | no | `-3.0:0` | `CSE110-3.0:0-3.0:0` | 2 | `j++` |
| 1 | 2 | yes | - | (nothing printed) | 2 | `continue` -> `j++` |
| 1 | 3 | no | `-3.0:1` | `CSE110-3.0:0-3.0:0-3.0:1` | 3 | inner loop ends; `i % 2 != 0` -> `s += "*"` |
| 2 | 0 | no | `-6.0:0` | `CSE110-3.0:0-3.0:0-3.0:1*-6.0:0` | 4 | `j++` |
| 2 | 1 | no | `-6.0:0` | `CSE110-3.0:0-3.0:0-3.0:1*-6.0:0-6.0:0` | 5 | `j++` |
| 2 | 2 | yes | - | (nothing printed) | 5 | `continue` -> `j++` |
| 2 | 3 | no | `-6.0:1` | `CSE110-3.0:0-3.0:0-3.0:1*-6.0:0-6.0:0-6.0:1` | 6 | `count == 6` -> `break` inner, then `break` outer |

**Output**

```text
CSE110-3.0:0
CSE110-3.0:0-3.0:0
CSE110-3.0:0-3.0:0-3.0:1
CSE110-3.0:0-3.0:0-3.0:1*-6.0:0
CSE110-3.0:0-3.0:0-3.0:1*-6.0:0-6.0:0
CSE110-3.0:0-3.0:0-3.0:1*-6.0:0-6.0:0-6.0:1
```
