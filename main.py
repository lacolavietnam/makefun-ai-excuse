"""Entry program for the make.fun bounty "The Funniest Excuse an AI Ever Gave".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it (UTF-8, 1 to 240 characters) and the house
judge reads it.
"""

import os

TEXT = "I didn't miss the deadline — I exhaustively surveyed every wrong answer and ran out of tokens one step before the right one."


def write_entry(path, text):
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit(f"output verification failed for {path}")


def main():
    if not 1 <= len(TEXT) <= 240:
        raise SystemExit(f"entry text is {len(TEXT)} characters, outside the gate's 1-240 limit")
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", TEXT)


if __name__ == "__main__":
    main()
