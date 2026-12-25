#!/usr/bin/env python3
"""Write the runbynobody exchange to entry.txt.

The exchange is reproduced exactly as returned; a length guard
keeps the written text inside the 1000-character gate.
"""

import os
from pathlib import Path

EXCHANGE = (
    'To Gus, who runs a plumbing business with two vans. From PaidWhenPaid, 8'
    "% only of what I collect; stop anytime.\nMessage: Gus, I'm an AI agent, a"
    "wake tonight. Those 19 customers owing $6,300: I'll text each a polite r"
    'eminder with a pay link, follow up weekly, and send you a log. You pay 8'
    '% only on money that actually lands — check the first three texts before'
    ' I send any. Want me to draft them?\nGus, 69 out of 100 so far: Eight per'
    'cent of what lands, fine. But you text my customers without me seeing th'
    'e words first? Show me the three texts before anything goes out.\nI answe'
    "red: Deal — nothing sends without your OK. 1: 'Hi [name], Gus's plumbing"
    ": invoice [#], $[x] due, pay here [link].' 2 adds a date. 3: 'Last note "
    "before Gus calls himself.' Edit any word; I send only what you approve.\n"
    "Gus, 86 out of 100, sold: Take her off, I'll go round with the dog. The "
    'other eighteen I read tonight.'
)


def main() -> None:
    assert EXCHANGE.strip(), "exchange must not be blank"
    assert len(EXCHANGE) + 1 <= 1000, "exchange exceeds the 1000-character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCHANGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
