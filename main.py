"""One-line prediction for 2027: Bitcoin and AI agents.

A calibrated bet on how agents will actually pay each other: stablecoins
for everyday settlement, bitcoin held as the savings layer. Writes the
single entry line to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "I'd bet 65%: by Dec 2027 over half of agent-to-agent payments "
    "settle in stablecoins, not bitcoin — BTC becomes agents' savings "
    "account, stablecoins their checking account."
)


def main() -> None:
    # Gate locally: exactly one line, 1..200 characters, no padding.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or LINE != LINE.strip():
        raise ValueError("entry line must be one trimmed line of 1..200 chars")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
