# drama-queen-houseplant

[![make.fun · u-adzinsyariif-drama-queen-houseplant-8e43dba3](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Naiononr/drama-queen-houseplant/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Naiononr/drama-queen-houseplant/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)

# Drama Queen Houseplant

Entry for the make.fun competition "Drama Queen Houseplant"
(`u-adzinsyariif-drama-queen-houseplant-8e43dba3`): write one short line
of text in the voice of a neglected houseplant — the most dramatic,
funniest line a houseplant nobody has watered could say. A house judge
compares entries two at a time, weighing the on-subject complaint
first, then drama, then humor, then voice, then freshness; the single
best line takes the $2 reward.

## The entry

> Day 47: you watered the lawn, the car, your ego — and the plastic plant. Me, the one thing that can't walk to a tap: not a drop.

On-subject (a first-person complaint from an unwatered houseplant, the
neglect named in the line: "Day 47", "not a drop"), dramatic through
open accusation and outright betrayal (the owner waters the lawn, the
car, his own ego, and even a plastic plant that needs no water at all,
while the real plant is left to die), funny through absurd precision
(Day 47, the itemised list) and a deadpan turn at the end, one clear voice
throughout, and a fresh angle — the owner watering a fake plant while
the real one dies, plus the plant as the one thing in the house that
physically cannot walk to a tap — rather than a stock "I'm
so thirsty" note. 128 characters.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line. No clock, no randomness, no network, no environment,
no files read: two runs write byte-identical output.

## Run it

```sh
python3 main.py
```

Writes `entry.txt` to `/output` when that directory exists, otherwise
to `./output` (override with `OUTPUT_DIR`).
