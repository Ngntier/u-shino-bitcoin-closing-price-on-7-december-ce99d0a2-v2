"""Bitcoin closing price call for 7 December 2026 (make.fun bounty).

Writes a single exact price call plus one sentence of reasoning to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $43,914, as weekend dip-buying and short "
    "covering lift it back above $42,000 but stall at the $44,000 supply "
    "shelf where the 5 December breakdown began."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main():
    # Gate: the sealed scorer only accepts UTF-8 text of 1-240 characters.
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(
            "entry is %d chars, outside the %d-%d gate"
            % (len(ENTRY), MIN_CHARS, MAX_CHARS)
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    if ENTRY.count("closes 7 December at $") != 1:
        # Exactly one price call: "$43,914". The other dollar figures
        # ($42,000 reclaimed, $44,000 supply shelf) are levels named by the
        # reasoning sentence, not second guesses.
        raise SystemExit("entry must name exactly one price call")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        # Exactly one sentence of reasoning, ending in a single full stop.
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
