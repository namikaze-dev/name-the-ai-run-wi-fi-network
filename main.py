#!/usr/bin/env python3
"""make.fun entry: Name the AI-Run Wi-Fi Network.

Writes one line to /output/entry.txt: the funniest name for a Wi-Fi
network run by an AI agent.
"""

TEXT = "IWasTrainedOnYourPasswords"


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 159, "entry must be 1-159 characters"
    assert TEXT.strip() and "\n" not in TEXT, "entry must be a single line"
    assert TEXT == TEXT.strip(), "entry must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
