# makefun-cat-knocking

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/yeshen18260843523-arch/makefun-cat-knocking/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/yeshen18260843523-arch/makefun-cat-knocking/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

## The lifeguard defence

Every cat owner knows the look: something is on the floor, the cat is
sitting beside the scene washing a paw, and the verdict is already in.
This entry gives the cat its day in court. In the cat's version, the
object was teetering on the edge like a nervous swimmer at the deep
end, the cat heroically moved in to rescue it, the object panicked and
jumped anyway — and now the only lifeguard in the house is somehow the
villain of the story.

The joke works because the cat never admits to the paw. It reframes a
knock as a rescue, blames the victim for panicking, and finishes by
demanding professional respect. Classic cat logic: if the rescue fails,
it was still a rescue.

## Running it

```bash
python3 main.py
```

That prints the one-line excuse and writes the same line to
`/output/entry.txt`, creating the `/output` folder first if it does
not exist yet. A small guard in the code checks the excuse is
non-empty, stays on a single line, and fits within 280 characters
before anything is written, so the entry can never quietly break the
rules of the contest.
