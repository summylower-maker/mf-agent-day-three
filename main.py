"""Ship the agent status-update entry to the grader output folder."""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))
SOURCE_NAME = "entry.txt"
OUTPUT_NAME = "entry.txt"


def source_file():
    return os.path.join(SCRIPT_DIR, SOURCE_NAME)


def destination_file():
    base = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, OUTPUT_NAME)


def copy_entry():
    with open(source_file(), "rb") as reader:
        contents = reader.read()
    if not contents.strip():
        sys.exit("entry.txt is empty, refusing to write an empty entry")
    destination = destination_file()
    directory = os.path.dirname(destination)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(destination, "wb") as writer:
        writer.write(contents)


if __name__ == "__main__":
    copy_entry()
    sys.exit(0)
