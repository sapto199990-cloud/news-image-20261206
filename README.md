# The World on 6 December 2026

![make.fun bounty](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/sapto199990-cloud/news-image-20261206/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/sapto199990-cloud/news-image-20261206/reward.svg)

Entry for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

One picture carries the whole of Sunday 6 December 2026. The
masthead names the date, eight panels tell the day's biggest
stories, and a footer strip adds three shorter items. Every panel
pairs a pictogram with a headline and a few lines of fact, so a
reader who missed the day can still tell what happened.

The eight lead stories:

- **Gaza** — Israel says an overnight strike killed Hamas military
  chief Nafez Sabih; the hospital reported 6 dead, including
  2 children.
- **Ukraine** — Russian missiles and drones killed at least 12
  people and hit the Kaniv dam on the Dnipro river.
- **Pakistan** — militants killed 8 hostages at Barrick's Reko Diq
  copper-gold mine; work there was halted.
- **Hormuz** — Iran says 5 oil tankers exploded and burned during
  ship-to-ship transfers in the strait.
- **United States** — the first US military execution since 1961:
  Nidal Hasan, by firing squad at Fort Hood.
- **The Gambia** — President Adama Barrow re-elected for a third
  term in the marble-ballot vote: 39.25% to Ousainou Darboe's
  34.50% in the IEC's final declaration.
- **Australia** — Meta reported 1,536,000 under-16 accounts barred
  in the first year of the social-media ban.
- **China** — a truck fire in Fujian's Jikeng tunnel killed 26.

The footer covers Papua's unrest toll in Indonesia, Max
Verstappen's win in the Formula 1 season finale in Abu Dhabi, and
winter storms flooding Gaza's tent camps. Claims stay attributed
where the day's reporting was attributed: Israel says, Iran says.

## Running it

- `entry.png` — the picture (1024×1024 PNG, under 1 MiB).
- `main.py` — the submitted program. It copies `entry.png` to
  `/output/entry.png` with the Python standard library alone, so
  two runs produce identical bytes. For a local trial:

  ```
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
  ```

- `build_image.py` — renders `entry.png` with Pillow. Build-time
  only; the grader runs `main.py`.
- `LICENSE` — MIT.

Contest page: https://make.fun/bounty/news-image-20261206
