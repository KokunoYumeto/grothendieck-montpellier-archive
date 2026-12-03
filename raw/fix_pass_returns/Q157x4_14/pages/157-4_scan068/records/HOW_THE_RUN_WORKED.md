# How the run worked: Q157x4_14_157-4_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_14_157-4_068

Page: cote 157-4, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 17:34:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:16:54 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=15
2026-12-03 17:17:43 UTC  CROP  P02 P02_c01.jpg scan_box=1022,203,1265,328 size=700x360
2026-12-03 17:17:44 UTC  CROP  P02 P02_c02.jpg scan_box=1338,218,1511,384 size=700x672
2026-12-03 17:17:44 UTC  CROP  P03 P03_c01.jpg scan_box=381,388,729,489 size=700x203
2026-12-03 17:17:45 UTC  CROP  P05 P05_c01.jpg scan_box=774,404,1466,546 size=700x144
2026-12-03 17:17:45 UTC  CROP  P10 P10_c01.jpg scan_box=1130,984,1432,1103 size=700x276
2026-12-03 17:17:46 UTC  CROP  P12 P12_c01.jpg scan_box=1466,1847,1667,1966 size=700x414
2026-12-03 17:17:46 UTC  CROP  P13 P13_c01.jpg scan_box=864,1972,1170,2069 size=700x222
2026-12-03 17:17:47 UTC  CROP  P14 P14_c01.jpg scan_box=644,2024,1308,2138 size=700x120
2026-12-03 17:17:47 UTC  CROP  P15 P15_c01.jpg scan_box=616,2152,911,2272 size=700x285
2026-12-03 17:17:48 UTC  CROP  P15 P15_c02.jpg scan_box=1092,2105,1532,2256 size=700x240
2026-12-03 17:18:40 UTC  READINGS  places=8 letters=8 seen_sha256=f72129981e0d96091dca7386af1790fa7a5367a5fa905c93e4ed2af276ed0e2c
2026-12-03 17:20:38 UTC  APPLY  places=8 changed=6 page_sha256=f5aec29b7399da18ee5676e752e31245103cdf858773038f8410d2bcf56376bd answers_sha256=8ebeaab3eda8acc181e7e9d39f108ee8d64bea58078da97dc1859367576d31b3 unknown_commands=0
2026-12-03 17:20:38 UTC  DONE  all conditions hold
2026-12-03 17:34:34 UTC  DONE  all conditions hold
```
