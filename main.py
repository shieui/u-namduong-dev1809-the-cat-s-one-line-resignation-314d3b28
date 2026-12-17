"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line, from a house cat to its human,
to /output/entry.txt. The line is validated against the contest limits
(at most 25 words, 1-200 characters, exactly one line) before writing.
"""

import os

MAX_WORDS = 25
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"

# The resignation is built as a formal notice followed by three grievances
# every cat owner recognises -- the ignored 6 a.m. yowling, the late dinner,
# the resentfully cleaned litter tray ("my toilet") -- and closes on the
# sting: affection the cat never approved in the first place.
OPENING = "Effective immediately, I resign"
GRIEVANCES = (
    "despite 6 a.m. yowling",
    "dinner arrives late",
    "my toilet is cleaned resentfully",
    "you beg for affection I never approved",
)
LINE = f"{OPENING}: {GRIEVANCES[0]}, {GRIEVANCES[1]}, {GRIEVANCES[2]}, and {GRIEVANCES[3]}."


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("resignation must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    words = line.split()
    if not words or len(words) > MAX_WORDS:
        raise ValueError(f"line is {len(words)} words, limit is {MAX_WORDS}")
    return line


def output_path() -> str:
    # The grader reads /output/entry.txt; the env override exists only so
    # the entry can be tested locally without touching /output.
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def main() -> None:
    line = validate(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # The grader may read as another user; never chmod /output itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
