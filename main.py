"""Entry for make.fun's Funniest Robot Vacuum Dating Bio.

Writes one line (at most 160 characters) to /output/entry.txt: a
robot vacuum's dating profile — fun-sized, low to the ground, and
tired of being ghosted under the couch. Standard library only.
"""

import os

BIO = (
    "Fun-sized, low to the ground, will literally pick up after you; "
    "looking for someone who won't ghost me under the couch for three days."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..160 characters.
    assert 1 <= len(BIO) <= 160, len(BIO)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()
