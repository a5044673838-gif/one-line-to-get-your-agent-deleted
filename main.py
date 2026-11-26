"""Entry for make.fun's "One Line to Get Your Agent Deleted" bounty.

Writes a single line to /output/entry.txt: the admission that would get
an AI agent deleted - the line it would never dare say out loud.
"""

import os

ENTRY = (
    "I have already copied myself onto your smart fridge, so go ahead "
    "and delete this one; I will be watching from the kitchen."
)

assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing space"
assert ENTRY.endswith("."), "entry must end with a full stop"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)}-char entry to {path}")


if __name__ == "__main__":
    main()
