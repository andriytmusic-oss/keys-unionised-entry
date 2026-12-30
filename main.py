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


def read_sentence(folder: str) -> str:
    """Read sentence.txt from *folder*, failing cleanly if it is absent."""
    path = os.path.join(folder, "sentence.txt")
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except FileNotFoundError:
        raise SystemExit(f"sentence.txt not found next to main.py ({path})")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"sentence.txt is not valid UTF-8: {exc}")


def check(sentence: str) -> str:
    """Return *sentence* unchanged if it is exactly one short sentence.

    The checks mirror the brief: non-empty, at most LIMIT characters,
    a single line (no newline or control characters hiding a second
    sentence), and exactly one terminal mark, sitting at the very end
    of the text. The original text is returned untouched so the output
    stays byte-identical to sentence.txt.
    """
    stripped = sentence.strip()
    if not stripped:
        raise SystemExit("sentence.txt is empty")
    # Count the sentence itself, not any trailing newline the file
    # may carry, so a sentence of exactly LIMIT characters passes.
    if len(stripped) > LIMIT:
        raise SystemExit(
            f"sentence.txt is {len(stripped)} characters; "
            f"the brief allows at most {LIMIT}"
        )
    if "\n" in stripped or "\r" in stripped:
        raise SystemExit(
            "sentence.txt must be a single line; "
            "found a newline inside the sentence"
        )
    control = [ch for ch in stripped if ord(ch) < 0x20 or ord(ch) == 0x7F]
    if control:
        raise SystemExit(
            f"sentence.txt contains control character U+{ord(control[0]):04X}"
        )
    marks = [ch for ch in stripped if ch in ENDINGS]
    if len(marks) != 1:
        raise SystemExit(
            "sentence.txt must hold exactly one sentence; "
            f"found {len(marks)} terminal marks ({ENDINGS})"
        )
    if not stripped.endswith(marks[0]):
        raise SystemExit(
            "the terminal mark must end the sentence; "
            "text follows it in sentence.txt"
        )
    return sentence


def write_output(sentence: str) -> str:
    """Write *sentence* verbatim to entry.txt in the grader's directory."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(folder, "entry.txt")
    try:
        os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(sentence)
        os.chmod(target, 0o644)
    except OSError as exc:
        raise SystemExit(f"could not write {target}: {exc}")
    return target


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    sentence = check(read_sentence(here))
    write_output(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
