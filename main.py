"""Empty Mug, 3 PM: one text, at most 160 characters.

Writes the mug's text message to /output/entry.txt when that directory
exists (the competition sandbox), otherwise prints it.
"""

import os

TEXT = (
    "hey. it's me, your mug. i'm empty, it's 3pm, and the desk plant "
    "is judging us both. refill me and i'll pretend this morning "
    "never happened."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
