# The Funniest One-Line Excuse for Being Late to Work

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/pumagin/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/pumagin/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

A tiny program that writes one punchy, original one-line excuse for being
late to work to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

The line is built as a micro-story: a specific time, a small culprit and a
concrete hiding place set the scene, then a ransom paid in raisins lands
the twist -- a negotiation, of sorts, which suits a desk-side apology.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` self-checks the gate before writing: a single UTF-8 line of
1-140 characters, not only whitespace.
