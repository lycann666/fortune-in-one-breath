"""Fortune in One Breath — writes one fortune line to entry.txt.

The fortune is assembled from named segments so each part of the
sentence is readable on its own; the assembled line is written
byte-identical, with no trailing newline.
"""

import os

MAX_ENTRY_LEN = 80

_SUBJECT = "Someone, somewhere,"
_VERB = "is envying"
_OBJECT = "the exact life you are scrolling past."

ENTRY = " ".join([_SUBJECT, _VERB, _OBJECT])


def main():
    text = ENTRY.strip()
    if not text or len(text) > MAX_ENTRY_LEN:
        raise SystemExit("entry length out of range: %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
