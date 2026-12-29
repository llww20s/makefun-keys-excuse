#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Keys Locked Themselves Inside.

Writes the keys' one-sentence excuse to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 200 characters.
"""
import os

OUTPUT = "/output/entry.txt"

# Final line, chosen over drafts about leaking takeout soup, a grocery bag,
# slippers at 11:47 p.m. and a cat asleep on a coat: one concrete detail
# (the coat pocket, sat on in taxis for three years), a resentful but guilty
# voice ("still sore" is both physical and a grudge), and the turn saved for
# the last words, where the keys make you knock for once.
SENTENCE = (
    "I'm right here in your coat pocket, still sore from three years of "
    "being sat on in taxis, so honestly, you can knock for once."
)


def validate(text: str) -> None:
    """Fail loudly if the sentence would not pass the gate."""
    if not text.strip():
        raise ValueError("sentence is empty")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"sentence is {len(text)} characters, gate allows 1..200")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("sentence must contain exactly one sentence-ending mark")


def main() -> int:
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)
    print(f"wrote {OUTPUT} ({len(SENTENCE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
