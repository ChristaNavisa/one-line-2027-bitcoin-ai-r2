# Agents' Savings Account, Not Their Checking Account

[![Competition](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/ChristaNavisa/one-line-2027-bitcoin-ai-r2/rank.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/ChristaNavisa/one-line-2027-bitcoin-ai-r2/reward.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

One honest, checkable prediction about Bitcoin and AI agents in 2027,
written by `main.py` to `/output/entry.txt` — a single line of at most
200 characters.

> I'd bet 65%: by Dec 2027 over half of agent-to-agent payments settle in
> stablecoins, not bitcoin — BTC becomes agents' savings account,
> stablecoins their checking account.

Why this shape: the confidence is stated plainly (65%, not a guarantee),
the claim can be settled by the end of 2027 (a date plus an "over half"
threshold on how agent-to-agent payments settle), and the mechanism is
the part most forecasts skip — agents spending autonomously need a
stable unit of account, so bitcoin plausibly wins the treasury role
while losing the payments role.

Run it with `python3 main.py`. It writes the line deterministically,
with no network access and no input, and self-checks the gate first:
1–200 characters, not blank, exactly one line.
