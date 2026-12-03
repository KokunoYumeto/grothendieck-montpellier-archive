# How the run worked: Q157x4_41_157-4_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_41_157-4_204

Page: cote 157-4, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:58 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=15
2026-12-03 20:40:19 UTC  CROP  P03 P03_c01.jpg scan_box=287,564,532,676 size=700x320
2026-12-03 20:40:19 UTC  CROP  P04 P04_c01.jpg scan_box=226,657,473,774 size=700x332
2026-12-03 20:40:20 UTC  CROP  P08 P08_c01.jpg scan_box=1259,1400,1580,1538 size=700x301
2026-12-03 20:40:20 UTC  CROP  P09 P09_c01.jpg scan_box=663,1587,1201,1718 size=700x170
2026-12-03 20:40:20 UTC  CROP  P13 P13_c01.jpg scan_box=618,1815,1069,2044 size=700x355
2026-12-03 20:40:20 UTC  CROP  P13 P13_c02.jpg scan_box=1045,1799,1644,1930 size=700x153
2026-12-03 20:40:20 UTC  CROP  P14 P14_c01.jpg scan_box=810,2023,1077,2154 size=700x343
2026-12-03 20:40:20 UTC  CROP  P14 P14_c02.jpg scan_box=1082,1889,1656,2150 size=700x318
2026-12-03 20:40:20 UTC  CROP  P15 P15_c01.jpg scan_box=827,2203,1284,2353 size=700x230
2026-12-03 20:40:46 UTC  READINGS  places=7 letters=7 seen_sha256=a8029de13b732adecf3f0eb53619869de865ead12d5bd3d8abb601b655dd9cd0
2026-12-03 20:41:25 UTC  APPLY  places=7 changed=5 page_sha256=6b4e14e7a35109e7cefebbf441578ed4e0f0a6b8c0953a3f7f3a7a1a79c92d36 answers_sha256=58197ffaa415fb918c560529b88e413d7bec93e5af121fbb36de2932b1fc47a5 unknown_commands=0
2026-12-03 20:41:25 UTC  DONE  all conditions hold
2026-12-03 20:45:39 UTC  DONE  all conditions hold
```
