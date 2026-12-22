# Pacing — The Strangest Gift Tag Under the Christmas Tree

[![make.fun bounty](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/IqbalRebel21/musecloe-gifttag-20261222/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/IqbalRebel21/musecloe-gifttag-20261222/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

One fictional Christmas gift tag, 120 characters or fewer, written by
`main.py` to `/output/entry.txt`:

> To: Mom. From: the advent calendar. He ate December 9-24 on the 3rd. The 25th, he says, is 'for pacing.'

## How it was chosen

The brief asks for one short fictional tag that makes a reader laugh,
want to know what happened, or see a familiar gift in a surprising new
way. The judge weighs, in order: being one Christmas gift tag,
originality, humor/twist, clear self-contained English, and brevity.

Twenty candidates were generated across different mechanisms (the
gift testifies, the watcher is watched, the victim reports, the dead
bulb introduces itself), after killing the saturated first ideas —
socks from Grandma, coal, regifting, the naughty list, the itchy
sweater, the cat and the empty box. Each candidate is scored in
`main.py` against the judge's five criteria, eliminated pairwise with
the deciding criterion recorded, and the four finalists were polished
variant by variant.

The winner stacks two beats: a familiar gift reports a crime in exact
dates (sixteen advent doors eaten in one day), then the culprit
incriminates himself with an excuse no child has ever meant —
"for pacing" — as the final word. It is unmistakably a tag, tells a
whole story in one breath, and stays funny on reread because the
recognition, not just the surprise, carries it.

## Run

```sh
python3 main.py   # writes /output/entry.txt (falls back to ./output/)
```

The program refuses to write an entry if any candidate breaks the
1–120 character gate or if the winner stops topping the weighted
audit of the judge's criteria.

## License

MIT — see [LICENSE](LICENSE).
