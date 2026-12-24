"""Late again, with an excuse that blames the alarm clock.

The clock did its job, the snooze button did its job better,
and the calendar invite moved itself -- allegedly.
The gate wants one funny line, 160 characters at most,
written as UTF-8 text to /output/entry.txt.
"""

from pathlib import Path

CAP = 160
EXCUSE = (
    "Sorry I'm late -- my alarm clock and I had a negotiation, "
    "it offered nine more minutes, and honestly it made some excellent points."
)


def destination() -> Path:
    sealed = Path("/output")
    folder = sealed if sealed.is_dir() else Path.cwd() / "output"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"excuse must be 1..{CAP} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must stay on one line")
    destination().write_text(line, encoding="utf-8")
    print(f"{line}  [{len(line)}/{CAP} chars]")


if __name__ == "__main__":
    main()
