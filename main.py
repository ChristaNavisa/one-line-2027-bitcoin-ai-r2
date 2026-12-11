"""Write one honest, checkable 2027 prediction about Bitcoin and AI agents.

The line stakes a probability, a date, and a measurable threshold, then
names the mechanism behind it: agents need a stable unit of account for
spending, so bitcoin's agent role is savings rather than payments.
"""

import os

LINE = (
    "I'd bet 65%: by Dec 2027 over half of agent-to-agent payments "
    "settle in stablecoins, not bitcoin \u2014 BTC becomes agents' "
    "savings account, stablecoins their checking account."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
