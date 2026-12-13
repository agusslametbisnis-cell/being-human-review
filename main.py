"""One-line product review of being human, star rating included.

Writes the review to entry.txt inside MAKEFUN_OUTPUT_DIR when the
grader sets it, otherwise to /output/entry.txt.
"""

import os

# The joke does its own maths: five stars minus three lands exactly
# on the two filled stars that close the line.
REVIEW = (
    "Five stars for taste buds, minus three because mine buys salad, "
    "lets it rot, then guiltily orders fries beside the lettuce corpse: "
    "★★☆☆☆"
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    # Brief gates: one line, at most 25 words, 1-180 characters.
    assert "\n" not in REVIEW
    assert len(REVIEW.split()) <= 25
    assert 1 <= len(REVIEW) <= 180
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
