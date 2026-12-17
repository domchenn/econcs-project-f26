# Matched 43/43 mechanism comparison

Same physical records, Play-In paths, utility and valuations; only draft allocation changes. 2027 is the repository's modeled baseline, not a complete official-rule implementation.

| Conference | Team | Opponent | 2019 threshold | 2027 threshold |
|---|---|---|---:|---:|
| same | A | C | 0.107884 | 0.251434 |
| same | A | T | 0.123101 | 0.229123 |
| same | B | C | 0.107884 | 0.251434 |
| same | B | T | 0.123101 | 0.229123 |
| different | A | C | 0.106279 | 0.248713 |
| different | A | T | 0.108951 | 0.241522 |
| different | B | C | 0.090060 | 0.269087 |
| different | B | T | 0.093803 | 0.257252 |

Threshold direction and draft gain sign are in conditional_thresholds.csv; do not infer tank-above for a negative gain.

| Conference | eta | 2019 pure NE | Modeled 2027 pure NE |
|---|---:|---|---|
| same | 0.050 | CC | CC |
| same | 0.100 | CC | CC |
| same | 0.115 | CT;TC | CC |
| same | 0.150 | TT | CC |
| same | 0.200 | TT | CC |
| different | 0.050 | CC | CC |
| different | 0.100 | CT | CC |
| different | 0.115 | TT | CC |
| different | 0.150 | TT | CC |
| different | 0.200 | TT | CC |
