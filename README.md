# Saturday 5 December 2026 — World News in One Image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b391-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b391-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024x1024 image summing up the world news of Saturday
5 December 2026: 29 stories, 13 pictured, with a numbered world map,
a KPI strip, an ALSO list and a DATE CHECK box separating confirmed
facts from reported and claimed ones.

`gen.py` renders `entry.png` at build time with Pillow. `main.py`
(standard library only) copies `entry.png` into `MAKEFUN_OUTPUT_DIR`,
so both grader runs write identical bytes.
