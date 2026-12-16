"""Emit a single snooze excuse for the house judge.

The scene is deliberately small and physical: a blanket, one trapped
leg, an exact minute on the clock, and a ransom measured in the nine
minutes a snooze button actually grants. The final clause is the
payoff, phrased like instructions from a very calm negotiator.
"""

from pathlib import Path

MAX_CHARACTERS = 120
OUTPUT_NAME = "entry.txt"


def compose_excuse() -> str:
    """Assemble the excuse from its scene, demand, and payoff."""
    scene = "I snoozed because my blanket took my left leg hostage at 6:09"
    demand = "and demanded nine minutes,"
    payoff = "no sudden movements."
    return f"{scene} {demand} {payoff}"


def check_excuse(text: str) -> None:
    """Refuse anything the gate would reject before writing it."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if text != text.strip():
        raise ValueError("excuse must not carry edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must occupy exactly one line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"excuse exceeds {MAX_CHARACTERS} characters")


def deliver(text: str) -> Path:
    """Write to /output when available, else beside this file."""
    targets = (
        Path("/output") / OUTPUT_NAME,
        Path(__file__).resolve().parent / OUTPUT_NAME,
    )
    last_error: OSError | None = None
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError as error:
            last_error = error
    raise OSError("could not write the entry anywhere") from last_error


def main() -> None:
    excuse = compose_excuse()
    check_excuse(excuse)
    written_to = deliver(excuse)
    print(excuse)
    print(f"{len(excuse)} characters written to {written_to}")


if __name__ == "__main__":
    main()
