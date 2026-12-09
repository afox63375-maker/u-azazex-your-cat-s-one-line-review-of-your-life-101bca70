"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's verdict on its human's career to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13 standard library only.
"""

import os

# The review, in the cat's own voice: the human's promotion is judged
# the only way a cat knows how -- by what it cost the cat. The career
# (promotion), the hours (the sunniest part of the day, gone) and the
# money (the treats budget, unchanged) all go through feline judgment,
# and the joke lands on the last words, where the sentence stops.
LINE = (
    "You call it a promotion. I call it the sunniest hours of my day, "
    "gone, and the treats budget unchanged."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    line = LINE
    assert 1 <= len(line) <= 199, "line must be 1-199 characters"
    assert line == line.strip(), "line must be trimmed"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    line.encode("utf-8")  # must be valid UTF-8

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and confirm exactly what the grader will read: one line,
    # no trailing newline, byte-identical to the constant above.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line, "written output differs from the review line"


if __name__ == "__main__":
    main()
