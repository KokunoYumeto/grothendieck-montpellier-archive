# How the run worked: Q157x2_23_157-2_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_23_157-2_117

Page: cote 157-2, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:21 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=13
2026-12-03 15:48:45 UTC  CROP  P01 P01_c01.jpg scan_box=613,384,688,482 size=536x700
2026-12-03 15:48:46 UTC  CROP  P02 P02_c01.jpg scan_box=270,504,356,575 size=700x578
2026-12-03 15:48:46 UTC  CROP  P03 P03_c01.jpg scan_box=1329,451,1588,530 size=700x214
2026-12-03 15:48:46 UTC  CROP  P05 P05_c01.jpg scan_box=783,847,1216,939 size=700x149
2026-12-03 15:48:46 UTC  CROP  P05 P05_c02.jpg scan_box=777,1054,1242,1162 size=700x163
2026-12-03 15:48:46 UTC  CROP  P05 P05_c03.jpg scan_box=1197,900,1300,1092 size=376x700
2026-12-03 15:48:47 UTC  CROP  P05 P05_c04.jpg scan_box=1281,945,1668,1052 size=700x194
2026-12-03 15:48:47 UTC  CROP  P06 P06_c01.jpg scan_box=969,1193,1352,1293 size=700x183
2026-12-03 15:48:47 UTC  CROP  P07 P07_c01.jpg scan_box=537,1328,835,1412 size=700x197
2026-12-03 15:48:47 UTC  CROP  P10 P10_c01.jpg scan_box=1279,1904,1550,1993 size=700x230
2026-12-03 15:49:51 UTC  READINGS  places=7 letters=7 seen_sha256=f56705f13482574a5ddd9d1efe24907375cb848cc1eca37ad975b4fc12a07cae
2026-12-03 15:51:42 UTC  APPLY  places=7 changed=7 page_sha256=3a9e229990de11eb61ed8120b3e3d497bdf02be8f7b3341986651e6c5c571760 answers_sha256=4959c223b9f8966eadf2a62b1dac1900c32db307ed85fc6b0ea9d3518c5fe4e1 unknown_commands=0
2026-12-03 15:51:42 UTC  DONE  all conditions hold
2026-12-03 15:52:00 UTC  DONE  all conditions hold
```
