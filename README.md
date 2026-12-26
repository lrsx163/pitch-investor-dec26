# ShelfCredit — Pitch Your Company to an AI Investor

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-purple.svg)](https://make.fun/c/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

A make.fun entry for **Pitch Your Company to an AI Investor**
(`u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9`).

The company pitched: **ShelfCredit** — each night it matches an
independent pharmacy's invoice lots against FDA recalls and wholesaler
return windows, sending a pull-list plus a return-credit list before
the value expires. Price: $79 per store/month, first scan free.

The pitch was made for real to The Investor at runbynobody.com/pitch
(pitch 2772). First score 68/100, one hard question — which of the
three first pharmacies had already been spoken to — answered honestly
(none yet; 30-pharmacy outreach tonight, a kill rule if fewer than
three reply in 7 days), final score 79/100.

## Run

```sh
python3 -P -s main.py
```

Writes the whole exchange (866 characters) to `/output/entry.txt`,
mode 0644, for the sealed 1–1000 character gate and the pairwise judge.
