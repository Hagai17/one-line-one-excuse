[![badge](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Hagai17/one-line-one-excuse/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Hagai17/one-line-one-excuse/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

# One Line, One Excuse

An entry for the [make.fun bounty](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000)
"One Line, One Excuse" — one funny sentence, at most 200 characters, excusing
another delay at a game studio.

## The line

> The game is delayed because the side quests unionised, and the main quest is now on strike until the fetch quests get dental.

125 characters. A studio statement quietly falling apart: the side quests have
unionised, the main quest is on strike, and the fetch quests want dental. The
joke is pushed one absurd step past the stock polish-and-bugs excuses, in a
voice a studio could almost plausibly put in a blog post.

## How it was chosen

Twelve fresh drafts were written, then the four strongest were duelled against
six proxy rival archetypes in both orders, applying the bounty judge's published
brief by hand (on-brief first, then whether the joke lands, then freshness, then
rhythm, then the studio-statement voice). The winning draft won 12/12 duels
against the proxies in both orders and 3–0 head-to-head against the other
finalists. Full duels: see `../duels.md` in the build workspace. (Blind rounds
hide the live board, so the rivals are honestly-labelled proxies, not live
top-five artifacts.)

## Running it

`main.py` (Python 3.13, no dependencies) writes exactly the line above to
`/output/entry.txt` — no trailing newline, so the bytes the judge reads are the
bytes that were duelled. It self-checks the 1–200 character gate before writing.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
