# How the run worked: Q157x5_19_157-5_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_19_157-5_098

Page: cote 157-5, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:36 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=23
2026-12-03 15:50:55 UTC  CROP  P03 P03_c01.jpg scan_box=723,376,1017,467 size=700x217
2026-12-03 15:50:56 UTC  CROP  P06 P06_c01.jpg scan_box=1174,636,1325,719 size=700x385
2026-12-03 15:50:56 UTC  CROP  P07 P07_c01.jpg scan_box=491,932,757,1033 size=700x266
2026-12-03 15:50:56 UTC  CROP  P09 P09_c01.jpg scan_box=357,1139,569,1243 size=700x343
2026-12-03 15:50:56 UTC  CROP  P15 P15_c01.jpg scan_box=1227,1690,1500,1971 size=680x700
2026-12-03 15:50:57 UTC  CROP  P17 P17_c01.jpg scan_box=865,1900,1113,2039 size=700x392
2026-12-03 15:50:57 UTC  CROP  P21 P21_c01.jpg scan_box=980,2204,1647,2336 size=700x139
2026-12-03 15:50:57 UTC  CROP  P22 P22_c01.jpg scan_box=1350,2261,1561,2346 size=700x282
2026-12-03 15:50:57 UTC  CROP  P05 P05_c01.jpg scan_box=388,577,554,644 size=700x283 on=G02
2026-12-03 15:50:58 UTC  CROP  P15 P15_c02.jpg scan_box=1248,1828,1477,1972 size=700x440 on=G04
2026-12-03 15:52:07 UTC  CROP  X01 X01_c01.jpg scan_box=1256,1552,1578,1655 size=700x224 on=G04
2026-12-03 15:52:27 UTC  READINGS  places=8 letters=8 seen_sha256=03a269542b3f8c90866be261295f3f8365ca47b12ccd382361347f284939c4f5
2026-12-03 15:54:27 UTC  CROP  X02 X02_c01.jpg scan_box=1171,811,1357,909 size=700x369 on=G03
2026-12-03 15:55:37 UTC  APPLY  places=8 changed=7 page_sha256=c856c43838504509c543459b3e5b25989a844078708481848eb2a6d3347eaed6 answers_sha256=32e47db8bace55baef4a8e8dd019ef19be2a2b37228ba662283b81b8a59fbfe8 unknown_commands=0
2026-12-03 15:55:37 UTC  DONE  all conditions hold
```
