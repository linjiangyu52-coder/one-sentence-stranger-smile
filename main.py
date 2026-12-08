"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt after validating it:
exactly one sentence, 1-280 characters, no links, no wallet addresses.
Deterministic: the same sentence is written on every run.
Run: python3 main.py
"""

import os
import re

SENTENCE = (
    "I don't know you, but you walk like someone who just heard the good "
    "news they've been waiting all week for, and for a second it felt "
    "like I got some too."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(sentence: str) -> None:
    text = sentence.strip()
    if not text:
        raise ValueError("sentence is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, one sentence")
    if len(text) > 280:
        raise ValueError(f"sentence is {len(text)} chars, over the 280 limit")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("sentence must not contain a link")
    if re.search(r"\b[1-9A-HJ-NP-Za-km-z]{32,44}\b", text):
        raise ValueError("sentence must not contain a wallet address")
    endings = re.findall(r"[.!?]", text)
    if len(endings) != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE.strip() + "\n")
    print(f"OK ({len(SENTENCE.strip())} chars): {SENTENCE.strip()}")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
