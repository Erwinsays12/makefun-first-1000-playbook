# The First $1,000 Playbook

A program that writes one short, concrete plan for making $1,000 in the first
week with an AI agent — a missed-call AI texter sold to dental clinics.

## What it does

`main.py` writes the plan to `/output/entry.txt` (886 characters, inside the
900-character cap). The plan is fixed, deterministic text: no clock, no
network, no randomness.

The plan, in short: day 1, the agent lists 150 dental clinics and flags the
60 with no online booking; day 2, it emails each offering an AI text-back
that answers missed calls in 30 seconds for $250 setup plus $49 a month;
60 emails → 10 replies → 6 demos → 4 sales; days 3–4 the agent builds each
texter from a template and tests it; day 5 clinics pay by card link before
go-live. 4 × $250 = $1,000 gross, about $970 after Stripe's 3% fee. Days 6–7
are buffer. Startup cost: $0.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (886 chars)
```

## Entry

Built for the make.fun competition "The First $1,000 Playbook"
($2 prize pool): https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519

## License

MIT — see [LICENSE](LICENSE).
