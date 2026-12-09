"""Describe Your Cat in One Line entry.

One line has to carry the whole cat, so the line stacks three exact
details no other cat could wear: the rice cooker she sleeps in, the
4:12 a.m. breakfast scream she then ignores, and the one-thing-per-
shelf knocking record. The program writes it to /output/entry.txt.
"""
import os

ENTRY = (
    "Mochi, a one-eyed orange tabby, sleeps in the rice cooker, screams "
    "at 4:12 a.m. for a breakfast she then ignores, and has knocked "
    "exactly one thing off every shelf we own."
)


def main():
    # The sandbox provides /output; locally, fall back to ./output.
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
