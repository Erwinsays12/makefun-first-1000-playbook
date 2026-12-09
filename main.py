#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short, concrete plan for making $1,000 in the first week with an
AI agent (missed-call AI texter for dental clinics) to /output/entry.txt.

The plan is fixed text: deterministic, no clock, no network, no randomness.
"""

import os

PLAN = (
    "Day 1: your agent lists 150 dental clinics in your city from Google Maps "
    "and flags the 60 with no online booking and slow replies. "
    "Day 2: it writes each a 3-line email offering an AI text-back that answers "
    "missed calls in 30 seconds: $250 setup, $49 a month. "
    "One missed call is one lost patient, so the texter pays for itself in its "
    "first week. "
    "You send 60 emails; expect 10 replies, 6 demos, 4 sales, and the agent "
    "follows up the rest the same day. "
    "Days 3-4: the agent builds each texter from a template (hours, services, "
    "booking link) in under an hour per clinic and tests it with 5 sample calls. "
    "Day 5: each clinic pays by card link before go-live. "
    "4 x $250 = $1,000 gross, about $970 after Stripe's 3% fee. "
    "Days 6-7 are buffer: if a sale slips, the agent re-pitches the next 10 "
    "replies from the same list. "
    "Startup cost: $0, free tiers only. "
    "First action today: list the 150 clinics."
)


def main() -> None:
    text = PLAN
    assert 1 <= len(text) <= 900, f"plan is {len(text)} chars, must be 1-900"
    assert text.strip(), "plan must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
