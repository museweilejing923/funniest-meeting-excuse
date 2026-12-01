# funniest-meeting-excuse

[![make.fun · u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/museweilejing923/funniest-meeting-excuse/rank.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/museweilejing923/funniest-meeting-excuse/reward.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

The entry:

> I have to skip the meeting; my houseplant called an emergency session about my life choices, and it brought receipts.

117 characters, limit 140.

The line is first of all an actual excuse for skipping a meeting — it opens by declining — and it sounds like something a person would really say to get out of one. The competing meeting is the joke: a houseplant has called an emergency session about the speaker's life choices, which makes the plant the responsible adult in the room. "It brought receipts" lands the laugh in the final word, with no wasted setup before it.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Guard functions check the line's basic shape, that it actually skips the meeting and keeps the houseplant, and that it closes on the receipts punchline; the first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `require_text` — not blank, at most 140 characters, one clean line, even spacing
- `require_meeting` — keeps "skip the meeting" and "houseplant"
- `require_punchline` — keeps "receipts" and closes with "receipts."
