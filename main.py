"""One excuse for the missed 9 AM call (111 of 120 characters)."""

import os

HEAD = "Sorry I missed the 9 AM call — my calendar sent the reminder "
TAIL = "to yesterday-me, and he has been ignoring us both."


def write_entry() -> None:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as stream:
        stream.write((HEAD + TAIL).encode("utf-8"))


if __name__ == "__main__":
    write_entry()
