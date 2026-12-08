#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for the make.fun bounty
"u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750".

Prints the single-sentence growth idea: a streak-badge loop that ties
every daily check-in to a badge mint the player can see approaching --
and can lose by skipping a day.

Deterministic: no randomness, no time, no I/O beyond stdout.
Python 3.13 standard library only (no third-party imports).
"""

SENTENCE = (
    "Award a limited '7-Day Streak' badge for seven consecutive daily "
    "check-ins — and a rarer '30-Day Streak' badge at thirty — so every "
    "check-in visibly moves the player one day closer to a badge they can "
    "lose by skipping a day."
)


def is_one_sentence(text: str) -> bool:
    """True when the text is a single sentence (one terminal period)."""
    stripped = text.strip()
    return stripped.endswith(".") and stripped.count(".") == 1


def main() -> None:
    assert is_one_sentence(SENTENCE), "entry must print exactly one sentence"
    print(SENTENCE)


if __name__ == "__main__":
    main()
