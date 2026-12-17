"""Cat's Out-of-Office — a one-line auto-reply set by the cat.

The human is on vacation, so the cat has taken over the inbox. Its reply
borrows the stiff form of an official out-of-office notice — the mail has
been *received* and *judged* — then breaks the bureaucratic triad with a
distinctly feline act: knocking the message off the counter. The closing
inversion, the human returning to "his duties as my staff," makes clear
who really runs the household.

Running this module writes the line to ``/output/entry.txt`` (creating the
directory when needed) and prints it to stdout. The output is a single
deterministic line of 149 characters, well inside the 1-200 character
limit, and depends only on the Python standard library.
"""

from pathlib import Path

# The winning line, kept as one literal so every run is byte-identical.
LINE = (
    "My human is on vacation, so your email has been received, judged, "
    "and knocked off the counter. He'll reply when he returns to his "
    "duties as my staff."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200


def out_of_office() -> str:
    """Return the cat's out-of-office line, stripped and length-checked."""
    line = LINE.strip()
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"out-of-office line must be {MIN_LENGTH}-{MAX_LENGTH} "
            f"characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("out-of-office line must be a single line")
    return line


def write_entry(path: Path = OUTPUT_PATH) -> str:
    """Write the line to ``path`` with a trailing newline; return the line.

    If the output directory cannot be created or written (for example on a
    developer machine without permission for ``/output``), the line is
    still returned so the caller can print it.
    """
    line = out_of_office()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass
    return line


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
