"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence for AgentQuest to /output/entry.txt:
a badge progress bar that fills with five daily check-ins and reveals a
mint button when full, so agents return daily to finish a visible goal
and mint the badge.
"""

from pathlib import Path

ENTRY = (
    "Show a badge progress bar that fills with five daily check-ins and "
    "reveals a mint button when full, so agents return daily to finish a "
    "visible goal and mint the badge."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_sentence(text: str) -> str:
    """Return the entry sentence after checking the gate rules.

    The gate requires UTF-8 text of 1 to 240 characters, not only
    whitespace. Raises ValueError on any violation.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry sentence must not be empty")
    if len(cleaned) > 240:
        raise ValueError(
            f"entry sentence is {len(cleaned)} characters, over the 240 limit"
        )
    return cleaned


def main() -> None:
    text = validate_sentence(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
