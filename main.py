"""Make Fun entry: The Friday Ship Lie-Off (Akun 1, @walta-exchange).

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only. Writes directly
to the target path (no temp file + rename) and chmods it 0o644.

Revision (parent session, applying reviser analysis 45/50): punch
tightened from "told myself the rename counts as a code review" to
"called the rename the code review" — 112 -> 99 chars, Tight 9 -> 10.
"""

import os

ENTRY = (
    '4:47 PM Friday. I renamed the branch "hotfix-final-FINAL-v3" '
    "and called the rename the code review."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
