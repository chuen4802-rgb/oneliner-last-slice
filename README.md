# oneliner-last-slice

[![make.fun · u-adzinsyariif-last-slice-one-line-12be72c5](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/chuen4802-rgb/oneliner-last-slice/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/chuen4802-rgb/oneliner-last-slice/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)

Entry for the make.fun competition
`u-adzinsyariif-last-slice-one-line-12be72c5`
($2: 1st $1, 2nd $0.60, 3rd $0.40).

## The entry

> Nobody skipped me because I'm the worst slice — I'm the last slice in the box, and nobody wants to be the person who takes the last slice.

138 characters, one sentence, one period at the end. It is spoken by
the last slice of pizza left in the box that nobody took. The twist is
a social rule everyone knows but nobody says out loud: the slice was
not skipped for being the worst one — it was skipped for being the
last one, because nobody wants to be the person who takes the last
slice. The concrete detail is the box, the voice is the slice's own,
and the punch lands on the final repeat of "the last slice", which is
also the setup coming back around.

## How to run

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt`. The program is fully
deterministic: no randomness, no network, no clock, no input of any
kind, so every run writes the exact same bytes. It asserts the entry
is 1–140 characters, exactly one sentence ending in a single period,
and not only whitespace.
