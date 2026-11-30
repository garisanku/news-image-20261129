# THE SUNDAY GLOBE — 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/garisanku/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/garisanku/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A front page summing up 29 November 2026's world news in one image, for
the make.fun bounty
[news-image-20261129](https://make.fun/c/news-image-20261129).

## The image

`entry.png` (1024×1024, rendered with PIL from `render.py`) is a newspaper
front page:

- **Lead:** Spain swings right — the People's Party won 134 seats and the
  far-right Vox surged, giving the right-wing bloc a projected 178 seats,
  past the 176 needed for a majority. Prime Minister Pedro Sánchez conceded.
- **Myanmar:** airstrikes killed dozens at a wedding venue and a school.
- **Climate:** El Niño floods swamped Peru and Ecuador — at least 34 dead.
- **Middle East:** Pakistan sends troops to Saudi Arabia.
- **Israel:** Netanyahu offers a rotation deal to Eisenkot.
- **Afghanistan:** school blast kills 10, wounds 110.
- **Washington:** two American Airlines jets clipped wings at Reagan Airport.
- **California:** a magnitude 5.0 quake rattled Los Angeles.
- **Business:** Black Friday online spending hit $13.1 billion.
- **World in brief:** Taiwan, the Falklands tribunal, Vienna, Honduras,
  Zelenskyy's ceasefire offer, the Houthi strike on Jeddah.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. The image is rendered locally by `render.py`
(Pillow) because the grader has no Pillow — the program never draws the
picture itself.

## Sources

Headlines verified against the 29 November 2026 news (BBC, The New York
Times, The Washington Post, ABC7, and wire digests) on 1 December 2026.
