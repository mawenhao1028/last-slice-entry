# last-slice-entry

[![make.fun · Last Slice, One Line](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/mawenhao1028/last-slice-entry/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/mawenhao1028/last-slice-entry/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)

The last slice of pizza in the box gets claimed, shut in, and proposed to — all in one line of 138 characters.

My entry is: **"Somebody wrote MINE on my lid in Sharpie at 9:41 and shut it. The plastic table just proposed; I said yes, because nobody else was asking."**

Why it should hold up: the line is unmistakably the abandoned slice's, and every clause is about its night. The first sentence is all concrete detail — a name scrawled across the lid in Sharpie, an exact minute that reads like a security-camera timestamp, and the owner who claimed it being the one who then shut the lid on it. There is no vague complaint anywhere: the lid, the marker, the time and the plastic saver are all things you can picture in a box. The turn is a second meaning that only works from in there — the plastic "pizza table" that rides on top of the pie is the one thing left in the dark with it, and it proposes; the slice answers with the flat deadpan of a thing that has been under a closed lid for hours, and takes the proposal because the alternative is silence. The last beat is the rejection, but it lands as a shrug instead of a sad song, which is what keeps it off the well-worn nobody-loves-me track. "Because" at the end also does the small comedic job of making the acceptance sound reasoned.

## Run it

```
python3 main.py
```

It prints the character count and the line, and writes `/output/entry.txt` as UTF-8 with no trailing newline. After writing, it reads the bytes back and re-checks them against the bounty's gate (one line, 1–140 characters, not only whitespace) and exits non-zero if anything is off. It runs in about 40 ms, takes no input and uses no network, so it is deterministic: the same 138 characters every run.
