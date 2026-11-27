# THE WORLD TODAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/alpha-working/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/alpha-working/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026,
for the make.fun bounty `news-image-20261126`.

![entry](entry.png)

## What the image shows

24 stories, every one first reported on 26 Nov 2026: three lead panels
(Russia's 113-drone attack on Ukraine, Israel's threat to displace one
million in Gaza, two tankers mined at Hormuz), ten numbered cards, and
eleven briefs — across Europe, the Middle East, Asia, Africa, the
Americas and world culture. A key-numbers strip, a region strip, a
field-count strip and a UTC first-reported timeline sit under the
masthead; lead and card badges carry their first-reported UTC times,
and the footer records the date check.

## How it runs

`python3 main.py` copies the pre-built `entry.png` (1024x1024, under
1 MiB) to `/output/entry.png` or `$MAKEFUN_OUTPUT_DIR/entry.png`.
Standard library only, no network, deterministic: two runs write
identical bytes. The image itself is drawn by a Pillow build script
kept with the bounty workspace; the entry program only copies it.

## Sources

Stories were date-checked against the Daily Summary Of final edition
for 26 November 2026 (30 stories, 59 sources, each stamped with its
first-reported UTC time) and cross-checked with AP and Reuters
summaries dated 26 Nov 2026. See `NEWS_BRIEF.md` for the full list and
the other-day stories deliberately excluded.

## License

MIT. See `LICENSE`.
