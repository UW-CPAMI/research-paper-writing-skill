# Usage metrics

This branch holds the data behind the usage chart in the
[README](https://github.com/UW-CPAMI/research-paper-writing-skill#usage).
The [Usage metrics workflow](https://github.com/UW-CPAMI/research-paper-writing-skill/blob/main/.github/workflows/metrics.yml)
updates it once a day with `tools/metrics.py`. Do not edit it by hand.

| File | Contents |
|---|---|
| `usage.svg` | The chart shown in the README |
| `history.csv` | One row per day: stars, forks, watchers, release downloads (all time), and views, unique visitors, clones, and unique cloners for that day |
| `latest.json` | Downloads per release file, top referrers, and top pages from the last run |

All figures come from GitHub's API. Nothing is collected from the people who
use the skill.
