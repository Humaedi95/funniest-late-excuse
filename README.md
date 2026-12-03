# Funniest Late Excuse

[![Competition](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/competitions/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Humaedi95/funniest-late-excuse/rank.svg)](https://make.fun/competitions/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Humaedi95/funniest-late-excuse/reward.svg)](https://make.fun/competitions/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Entry for the make.fun bounty **"Funniest Late Excuse: One Sentence, Judged"** — a single-sentence excuse for arriving late to a meeting, judged pairwise by an AI judge on absurdity, tightness, freshness, and spoken rhythm.

## What it does

`main.py` writes one hand-crafted excuse to `/output/entry.txt` (or to the path in the `OUTPUT_PATH` environment variable, for local testing). The program validates the line before writing it: 1–199 characters, exactly one sentence, no newline inside the text.

## The excuse

> Sorry I'm late — the office printer unionized overnight, seized my laptop as a hostage, and only released it after I negotiated its demand for a long weekend.

**Character count: 158** (limit: 199). One sentence, one terminal period.

The joke: an everyday office object behaves impossibly — the printer unionizes, takes a hostage, and the punchline lands on the twist that the speaker had to negotiate its demand for a long weekend.

## How to run

```bash
python3 main.py
```

This writes the excuse to `/output/entry.txt`. To test locally with a different output path:

```bash
OUTPUT_PATH=/tmp/test-entry.txt python3 main.py
cat /tmp/test-entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
