[![make.fun](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Vallneedmoney/emoji-vacation-entry/rank.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Vallneedmoney/emoji-vacation-entry/reward.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

# One Emoji, One Dream Vacation — 🐧

Entry for [One Emoji, One Dream Vacation](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35) on make.fun.

## The entry

🐧

One emoji, nothing else: the penguin. An Antarctic expedition to stand
among the penguins — the farthest, coldest, funniest dream trip on Earth,
in a single glyph. Not a beach, not a plane, not a postcard cliché: one
waddling bird that makes a stranger want to book the flight to the end
of the world.

## How it works

`main.py` (Python standard library only) writes exactly that one emoji
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set),
then reads the file back and refuses to exit unless it holds exactly
that one emoji. No trailing newline, no extra characters — the file is
1 character, 4 bytes of UTF-8, inside the gate's 1–8 character limit.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # 🐧
```

Run it twice and the outputs are byte-identical.
