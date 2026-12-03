# How the run worked: Q157x1_23_157-1_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_23_157-1_116

Page: cote 157-1, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:58 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=17
2026-12-03 15:56:26 UTC  CROP  P01 P01_c01.jpg scan_box=803,104,1016,185 size=700x266
2026-12-03 15:56:26 UTC  CROP  P02 P02_c01.jpg scan_box=290,375,375,461 size=692x700
2026-12-03 15:56:26 UTC  CROP  P02 P02_c02.jpg scan_box=1448,336,1530,462 size=456x700
2026-12-03 15:56:26 UTC  CROP  P04 P04_c01.jpg scan_box=891,672,1400,778 size=700x146
2026-12-03 15:56:27 UTC  CROP  P05 P05_c01.jpg scan_box=1312,753,1436,832 size=700x446
2026-12-03 15:56:27 UTC  CROP  P06 P06_c01.jpg scan_box=418,885,591,999 size=700x461
2026-12-03 15:56:27 UTC  CROP  P07 P07_c01.jpg scan_box=1402,798,1586,905 size=700x407
2026-12-03 15:56:27 UTC  CROP  P10 P10_c01.jpg scan_box=920,1292,1360,1422 size=700x207
2026-12-03 15:56:27 UTC  CROP  P12 P12_c01.jpg scan_box=1285,1340,1445,1461 size=700x529
2026-12-03 15:56:28 UTC  CROP  P13 P13_c01.jpg scan_box=309,1601,462,1701 size=700x458
2026-12-03 15:56:28 UTC  CROP  P14 P14_c01.jpg scan_box=1324,1546,1574,1684 size=700x386
2026-12-03 15:56:28 UTC  CROP  P15 P15_c01.jpg scan_box=541,1786,679,1903 size=700x593
2026-12-03 15:56:28 UTC  CROP  P16 P16_c01.jpg scan_box=680,2139,827,2242 size=700x490
2026-12-03 15:56:29 UTC  CROP  P17 P17_c01.jpg scan_box=1061,2109,1235,2206 size=700x390
2026-12-03 15:56:29 UTC  CROP  X01 X01_c01.jpg scan_box=1386,1243,1634,1357 size=700x322 on=G03
2026-12-03 15:58:07 UTC  READINGS  places=13 letters=13 seen_sha256=73ac87ff49a0058a49af157e82aeb50471c9cc1c86dcdbfb897dd43bb5d733e7
2026-12-03 16:03:14 UTC  APPLY  places=13 changed=11 page_sha256=025ec21ab8191ef28e27618478ac947c8cdf521517053e9079a2019a56e4bb79 answers_sha256=e66892a8187e025d87e481ee2ec68b4a4f3329167f7c9927bd198867034efda0 unknown_commands=0
2026-12-03 16:03:15 UTC  DONE  all conditions hold
```
