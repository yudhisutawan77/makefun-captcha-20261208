"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken by the CAPTCHA itself to the human
trying to prove they are not a robot, to the entry output.
Standard library only.
"""

import os

CAPTCHA_LINE = (
    "You clicked 'I'm not a robot' in 0.3 seconds \u2014 faster than "
    "every robot I've ever tested. Congratulations: you're the most "
    "human robot I've met."
)

# Gate: the line must stay within the competition's 200-character cap.
assert len(CAPTCHA_LINE) <= 200, "entry line exceeds 200 characters"


def pick_entry_path():
    """Pick where entry.txt goes.

    ENTRY_OUT (a file path, or a directory holding entry.txt) wins,
    then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, and only as a
    last resort the current working directory.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def save_line(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    try:
        save_line(pick_entry_path(), CAPTCHA_LINE)
    except OSError:
        save_line(os.path.join(os.getcwd(), "entry.txt"), CAPTCHA_LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
