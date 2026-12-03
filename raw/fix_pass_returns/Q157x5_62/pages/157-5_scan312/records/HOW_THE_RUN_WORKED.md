# How the run worked: Q157x5_62_157-5_312

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_62_157-5_312

Page: cote 157-5, scan 312. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:15 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=29
2026-12-03 15:27:00 UTC  CROP  P01 P01_c01.jpg scan_box=744,15,868,96 size=700x457
2026-12-03 15:27:00 UTC  CROP  P02 P02_c01.jpg scan_box=753,187,913,267 size=700x350
2026-12-03 15:27:01 UTC  CROP  P03 P03_c01.jpg scan_box=925,194,1001,260 size=700x608
2026-12-03 15:27:01 UTC  CROP  P04 P04_c01.jpg scan_box=1159,277,1361,376 size=700x343
2026-12-03 15:27:02 UTC  CROP  P05 P05_c01.jpg scan_box=475,425,653,515 size=700x354
2026-12-03 15:27:02 UTC  CROP  P07 P07_c01.jpg scan_box=264,719,516,838 size=700x331
2026-12-03 15:27:02 UTC  CROP  P12 P12_c01.jpg scan_box=919,1644,1001,1720 size=700x649
2026-12-03 15:27:02 UTC  CROP  P15 P15_c01.jpg scan_box=814,1721,1071,1807 size=700x234
2026-12-03 15:27:02 UTC  CROP  P17 P17_c01.jpg scan_box=1459,1707,1591,1785 size=700x414
2026-12-03 15:27:03 UTC  CROP  P18 P18_c01.jpg scan_box=713,1820,830,1898 size=700x467
2026-12-03 15:27:03 UTC  CROP  P21 P21_c01.jpg scan_box=753,1838,1056,1925 size=700x201
2026-12-03 15:27:03 UTC  CROP  P27 P27_c01.jpg scan_box=643,2181,756,2268 size=700x539
2026-12-03 15:27:04 UTC  CROP  P30 P30_c01.jpg scan_box=29,1080,241,1891 size=183x700
2026-12-03 15:27:04 UTC  CROP  P31 P31_c01.jpg scan_box=19,1924,408,2225 size=700x542 on=G04
2026-12-03 15:27:04 UTC  CROP  X01 X01_c01.jpg scan_box=654,881,1012,985 size=700x203 on=G02
2026-12-03 15:30:20 UTC  READINGS  places=14 letters=14 seen_sha256=d7158249bc962a52969f1d7ef1a5e6524806181c407c58a037c69d27f02feef3
2026-12-03 15:33:03 UTC  CROP  P31 P31_c02.jpg scan_box=205,2012,252,2084 size=457x700 on=G04
2026-12-03 15:34:24 UTC  APPLY  places=14 changed=13 page_sha256=87c5f62f927e70bdab0186f98d7d56e9872fe706e8834e66f663a533b85d1096 answers_sha256=3cb7431b8d0057910ecab40fa07cfa472c2c76a9c273e11d673e8f7d5475e6da unknown_commands=0
2026-12-03 15:34:25 UTC  DONE  all conditions hold
```
