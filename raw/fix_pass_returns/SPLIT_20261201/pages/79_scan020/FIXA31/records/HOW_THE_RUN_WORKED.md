# How the run worked: FIXA31_79_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_020

Page: cote 79, scan 20. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:22:14 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 15:22:34 UTC  CROP  P01 P01_c01.jpg scan_box=438,77,592,171 size=700x427
2026-12-01 15:22:34 UTC  CROP  P02 P02_c01.jpg scan_box=901,169,1163,271 size=700x273
2026-12-01 15:22:34 UTC  CROP  P03 P03_c01.jpg scan_box=521,406,1190,510 size=700x109
2026-12-01 15:22:34 UTC  CROP  P03 P03_c02.jpg scan_box=526,511,934,630 size=700x204
2026-12-01 15:22:34 UTC  CROP  P03 P03_c03.jpg scan_box=1006,498,1334,620 size=700x260
2026-12-01 15:22:34 UTC  CROP  P03 P03_c04.jpg scan_box=1482,495,1675,585 size=700x326
2026-12-01 15:22:34 UTC  CROP  P04 P04_c01.jpg scan_box=581,815,889,910 size=700x216
2026-12-01 15:22:34 UTC  CROP  P04 P04_c02.jpg scan_box=969,787,1164,890 size=700x370
2026-12-01 15:22:50 UTC  CROP  P05 P05_c01.jpg scan_box=417,958,568,1016 size=700x269
2026-12-01 15:22:50 UTC  CROP  P06 P06_c01.jpg scan_box=480,990,782,1040 size=700x116
2026-12-01 15:22:50 UTC  CROP  P06 P06_c02.jpg scan_box=558,1012,942,1099 size=700x159
2026-12-01 15:22:50 UTC  CROP  P06 P06_c03.jpg scan_box=798,1037,863,1084 size=700x506
2026-12-01 15:22:50 UTC  CROP  P07 P07_c01.jpg scan_box=554,1194,1043,1279 size=700x122
2026-12-01 15:22:50 UTC  CROP  P09 P09_c01.jpg scan_box=296,1434,787,1508 size=700x105
2026-12-01 15:22:50 UTC  CROP  P11 P11_c01.jpg scan_box=678,1653,790,1711 size=700x362
2026-12-01 15:22:50 UTC  CROP  P13 P13_c01.jpg scan_box=463,2207,731,2304 size=700x253
2026-12-01 15:23:18 UTC  CROP  P03 P03_c05.jpg scan_box=1097,533,1165,614 size=588x700
2026-12-01 15:23:18 UTC  CROP  P06 P06_c04.jpg scan_box=574,984,740,1037 size=700x223
2026-12-01 15:23:18 UTC  CROP  P11 P11_c02.jpg scan_box=689,1646,793,1716 size=700x471
2026-12-01 15:23:20 UTC  READINGS  places=10 letters=13 seen_sha256=f0022c1d4c212f02672f997bb063fe90b52841065f73ba58999c4e5ed44c43a7
2026-12-01 15:24:17 UTC  APPLY  places=10 changed=2 page_sha256=f264b66060cedbf0ffe3708eb76a73555c7040755e156473639283a36ad5ba39 answers_sha256=978904e1dc3df8142a75ea045a9285480667400b4a1732a5963f62a228c9c143 unknown_commands=0
2026-12-01 15:24:17 UTC  DONE  all conditions hold
2026-12-01 15:33:44 UTC  DONE  all conditions hold
```
