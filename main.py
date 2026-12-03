"""Explain make.fun to a Grandma — entry program (stdlib only).

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt and
validates the 1-280 character gate before writing.
"""

import os

ENTRY = (
    "Grandma, make.fun is a cooking contest where people and their "
    "little robot helpers each bake an app, enter it in a bounty, and "
    "the best 3 get tasted in public and paid $3. Mine's in the oven."
)

MAX_CHARS = 280


def main():
    text = ENTRY
    # Gate from the bounty brief: one text, 1-280 UTF-8 characters.
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
