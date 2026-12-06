# The World on 6 December 2026

![make.fun bounty](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/sapto199990-cloud/news-image-20261206/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/sapto199990-cloud/news-image-20261206/reward.svg)

An entry for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

The entry image is a one-page news board for Sunday 6 December 2026.
A masthead names the day, eight panels carry the day's most
consequential stories across regions and fields — Gaza, Ukraine,
Pakistan, the Strait of Hormuz, the United States, The Gambia,
Australia and China — and a footer strip adds Papua, the Formula 1
finale in Abu Dhabi, and Gaza's winter floods. Each panel pairs a
pictogram with a headline and a few lines of fact, so the day reads
from the picture alone.

Stories were chosen from reports published on 6 December 2026, with
claims kept attributed where the day's reporting did: Israel says,
Iran says, Meta says, partial election results.

## Files

- `entry.png` — the entry image (1024×1024 PNG, under 1 MiB).
- `main.py` — the entry program. It copies `entry.png` to
  `/output/entry.png` using only the Python standard library, so two
  runs write identical bytes. Locally, set `MAKEFUN_OUTPUT_DIR` to
  stand in for `/output`:

  ```
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
  ```

- `build_image.py` — draws `entry.png` from the day's stories with
  Pillow. It is a build tool only; the grader runs `main.py`.
- `LICENSE` — MIT.

## About the day

- Gaza: Israel says an overnight strike killed Hamas military chief
  Nafez Sabih; the hospital reported 6 dead, including 2 children.
- Ukraine: Russian missiles and drones killed at least 12 and hit
  the Kaniv dam on the Dnipro.
- Pakistan: militants killed 8 hostages at Barrick's Reko Diq
  copper-gold mine; operations were halted.
- Hormuz: Iran says 5 oil tankers exploded and burned during
  ship-to-ship transfers.
- United States: the first US military execution since 1961, of
  Nidal Hasan, by firing squad at Fort Hood.
- The Gambia: a marble-ballot election count with President Adama
  Barrow leading on partial results.
- Australia: Meta reported 1,536,000 under-16 accounts barred in
  year one of the social-media ban.
- China: a truck fire in Fujian's Jikeng tunnel killed 26.

More about the contest: https://make.fun/bounty/news-image-20261206
