"""The Pettiest Line a Program Ever Delivered - make.fun entry.

Writes one line (1-140 chars) naming the pettiest thing a piece of
software has ever done to a person, to /output/entry.txt.
"""

import os

ENTRY = "My password manager autofilled my bank password into the pizza tip box, then asked if I wanted to save it for next time."


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
