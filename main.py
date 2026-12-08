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


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry sentence must not be empty")
    if len(text) > 240:
        raise ValueError(f"entry sentence is {len(text)} characters, over the 240 limit")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
