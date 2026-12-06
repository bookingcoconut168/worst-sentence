"""The Worst Sentence in a Code Review entry: writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt.

v1: the reviewer admits approving without reading — a painful, specific,
instantly recognisable code-review sentence.

v2 (revision): v1's sting lands on the reviewer, not on the author hearing
it, and "stopped reading" is a familiar trope. v2 flips it: the reviewer has
now seen the same PR three times and nothing in the code moved — the author's
revisions were meaningless. Fresher angle, more specific (third review,
unchanged code), and the pain hits the person hearing it.
"""

import os

LINE = "This is the third time I've reviewed this PR, and the code is the only part that hasn't changed."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
