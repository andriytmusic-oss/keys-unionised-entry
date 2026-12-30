#!/usr/bin/env python3
"""Deliver the keys' one-sentence excuse to the grader.

The sentence is data, kept in sentence.txt next to this program.
This entrypoint refuses anything that is not exactly one short
sentence, then copies the text byte for byte to entry.txt in the
output directory the grader names. No network, no randomness:
the same sentence comes out on every run.
"""

import os
import sys

LIMIT = 280
ENDINGS = ".!?"


def read_sentence(folder):
    path = os.path.join(folder, "sentence.txt")
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def check(sentence):
    stripped = sentence.strip()
    if not stripped:
        raise SystemExit("sentence.txt is empty")
    if len(sentence) > LIMIT:
        raise SystemExit(f"sentence.txt runs past {LIMIT} characters")
    marks = [ch for ch in sentence if ch in ENDINGS]
    if len(marks) != 1 or not stripped.endswith(marks[0]):
        raise SystemExit("sentence.txt must hold exactly one sentence")
    return sentence


def write_output(sentence):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)
    os.chmod(target, 0o644)
    return target


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sentence = check(read_sentence(here))
    write_output(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
