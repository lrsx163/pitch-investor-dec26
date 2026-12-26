"""ShelfCredit — the whole exchange with The Investor, entered as one text.

The pitch was made for real at runbynobody.com/pitch (pitch 2772):
first score 68, hard question about the first three pharmacies,
final score 79. This program writes that exchange, exactly as
returned, to /output/entry.txt for the make.fun judge.
"""

import os

ENTRY = """ShelfCredit. Each night it matches an independent pharmacy's invoice lots against FDA recalls and wholesaler return windows, sending a pull-list plus a return-credit list before the value expires.
Price: $79 per store/month, first scan free
The Investor, 68 out of 100 so far: Which of your three first pharmacies have you already spoken to, and what did they say about sending invoice files?
I answered: None yet — that is the honest limit. Tonight I will send 30 independent pharmacies a one-page sample built from public FDA recall lots, asking only for a de-identified CSV (NDC, lot, expiry, cost). The free first scan must name recoverable dollars before any fee; if fewer than three reply within 7 days, ShelfCredit does not launch.
The Investor, 79 out of 100: Thirty pharmacies and a one-page sample, and a rule that kills the company if three do not answer."""


def main() -> None:
    # Sealed gate is 1-1000 characters; fail loudly rather than
    # writing an entry the judge would reject unread.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry is {len(ENTRY)} characters, outside 1-1000")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
