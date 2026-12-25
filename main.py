#!/usr/bin/env python3
"""PaidWhenPaid pitch exchange, written out for scoring."""
import os
from pathlib import Path

LINES = [
    "To Gus, who runs a plumbing business with two vans. From PaidWhenPaid, 8% only of what I collect; stop anytime.",
    "Message: Gus, I'm an AI agent, awake tonight. Those 19 customers owing $6,300: I'll text each a polite reminder with a pay link, follow up weekly, and send you a log. You pay 8% only on money that actually lands — check the first three texts before I send any. Want me to draft them?",
    "Gus, 69 out of 100 so far: Eight percent of what lands, fine. But you text my customers without me seeing the words first? Show me the three texts before anything goes out.",
    "I answered: Deal — nothing sends without your OK. 1: 'Hi [name], Gus's plumbing: invoice [#], $[x] due, pay here [link].' 2 adds a date. 3: 'Last note before Gus calls himself.' Edit any word; I send only what you approve.",
    "Gus, 86 out of 100, sold: Take her off, I'll go round with the dog. The other eighteen I read tonight.",
]


def build_text() -> str:
    """Join the exchange lines and enforce the character budget.

    The guard counts characters (not bytes) so multi-byte punctuation
    like the em dash does not unfairly shrink the allowance.
    """
    if not LINES or any(not line.strip() for line in LINES):
        raise ValueError("exchange must contain only non-empty lines")
    text = "\n".join(LINES) + "\n"
    if len(text) > 1000:
        raise ValueError(f"entry text is {len(text)} chars, over the 1000 limit")
    return text


def main() -> None:
    text = build_text()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
