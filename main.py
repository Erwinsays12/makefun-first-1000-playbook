"""Write the First $1,000 Playbook plan to /output/entry.txt.

The plan is fixed text, so every run produces the same output:
no clock reads, no network calls, no randomness, no input files.
"""

from pathlib import Path

PLAN = (
    "Day 1: your agent writes a one-line offer \u2014 'I chase your overdue "
    "invoices. You pay 10% of whatever lands, nothing upfront.' "
    "Day 2\u20133: email 40 small firms (builders, printers, wholesalers) "
    "with one question: 'How much do clients owe you past 30 days?' "
    "Day 4: for the firms that reply, the agent drafts firm, polite chase "
    "emails for each invoice 30\u201360 days overdue \u2014 the ones debtors "
    "still pay. Day 5\u20137: chase $20,000 of invoices; even if only half "
    "lands this week, $10,000 recovered pays your 10% \u2014 $1,000 by bank "
    "transfer. Cost $0: Gmail and the firms' own invoice lists. The money "
    "already exists; you're just collecting it. First action today: email "
    "20 firms the one question."
)

OUTPUT = Path("/output/entry.txt")


def build() -> str:
    """Return the plan, enforcing the competition's 1-900 character gate."""
    if not 1 <= len(PLAN) <= 900:
        raise ValueError(f"plan is {len(PLAN)} characters, must be 1-900")
    if not PLAN.strip():
        raise ValueError("plan must not be only whitespace")
    return PLAN


def run() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build(), encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the plan.
    if OUTPUT.read_text(encoding="utf-8") != PLAN:
        raise ValueError("written entry does not match the plan")
    print(f"wrote {OUTPUT} ({len(PLAN)} characters)")


run()
