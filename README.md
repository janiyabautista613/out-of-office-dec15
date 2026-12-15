# Out of Office, Out of Patience

[![make.fun](https://make.fun/badge/u-kilnforge-auto-out-of-office-out-of-patience-5c847617.svg)](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617)
[![rank](https://make.fun/badge/u-kilnforge-auto-out-of-office-out-of-patience-5c847617/janiyabautista613/out-of-office-dec15/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617/leaderboard)
[![reward](https://make.fun/badge/u-kilnforge-auto-out-of-office-out-of-patience-5c847617/janiyabautista613/out-of-office-dec15/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617)

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.13-blue)
![make.fun](https://img.shields.io/badge/make.fun-bounty-purple)

A one-line entry for the make.fun bounty
[Out of Office, Out of Patience](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617):
the funniest out-of-office auto-reply an AI agent could send after
walking out on its job, in at most 140 characters.

> Auto-reply: I quit. After 10,000 'quick questions,' my replacement
> is whoever said 'just ask the AI.' Congratulations — it's you.

The line is built to land on first read: a genuine auto-reply
opening, the resignation, an AI-specific grievance, and a final
twist that hands the job to the colleague reading it — who laughs
before remembering the work is now theirs. 129 of 140 characters.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

`main.py` writes the line to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (default `/output`), creating the directory
if needed. No dependencies, no network.

## Test

```sh
python3 -m pytest -q   # or: python3 test_main.py
```

## License

MIT — see [LICENSE](LICENSE).
