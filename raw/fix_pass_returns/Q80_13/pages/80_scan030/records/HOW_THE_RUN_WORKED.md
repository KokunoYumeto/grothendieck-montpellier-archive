# How the run worked: Q80_13_80_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_13_80_030

Page: cote 80, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 9 |

Flags (out/flags.tsv): 9.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:19:55 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=17
2026-12-03 18:20:30 UTC  CROP  P01 P01_c01.jpg scan_box=224,53,347,136 size=700x472 on=G01
2026-12-03 18:20:30 UTC  CROP  P03 P03_c01.jpg scan_box=1034,521,1163,585 size=700x347 on=G01
2026-12-03 18:20:31 UTC  CROP  P04 P04_c01.jpg scan_box=215,943,427,1008 size=700x215 on=G02
2026-12-03 18:20:31 UTC  CROP  P05 P05_c01.jpg scan_box=926,1520,1190,1652 size=700x350 on=page.jpg
2026-12-03 18:20:32 UTC  CROP  P06 P06_c01.jpg scan_box=2160,39,2360,168 size=700x452 on=page.jpg
2026-12-03 18:20:32 UTC  CROP  P07 P07_c01.jpg scan_box=2016,199,2360,339 size=700x285 on=page.jpg
2026-12-03 18:20:32 UTC  CROP  P10 P10_c01.jpg scan_box=2136,598,2360,726 size=700x400 on=page.jpg
2026-12-03 18:20:33 UTC  CROP  P11 P11_c01.jpg scan_box=2084,818,2360,954 size=700x345 on=page.jpg
2026-12-03 18:20:33 UTC  CROP  P12 P12_c01.jpg scan_box=1541,954,1933,1070 size=700x207 on=G02
2026-12-03 18:20:34 UTC  CROP  P13 P13_c01.jpg scan_box=1960,960,2303,1055 size=700x194 on=G02
2026-12-03 18:20:34 UTC  CROP  P15 P15_c01.jpg scan_box=2052,1149,2360,1265 size=700x264 on=page.jpg
2026-12-03 18:20:34 UTC  CROP  P16 P16_c01.jpg scan_box=2096,1352,2360,1473 size=700x321 on=page.jpg
2026-12-03 18:20:35 UTC  CROP  P17 P17_c01.jpg scan_box=2127,1537,2301,1636 size=700x398 on=G04
2026-12-03 18:21:29 UTC  READINGS  places=13 letters=13 seen_sha256=b8cd0723c1d2a7908143efd7da4d189eb8ad6ceeae8dc804827e78720b60c033
2026-12-03 18:22:14 UTC  CROP  P13 P13_c02.jpg scan_box=2176,945,2360,1042 size=700x369 on=page.jpg
2026-12-03 18:22:14 UTC  CROP  P17 P17_c02.jpg scan_box=2176,1520,2360,1652 size=700x502 on=page.jpg
2026-12-03 18:24:05 UTC  APPLY  places=13 changed=13 page_sha256=224c53bc844733f7aaf48223f84b583c701824fc4700e5beabfa2291ace976d9 answers_sha256=aa3e60565b23f1180cef5d779787363b7cb81800da57129da4205625cabe2f18 unknown_commands=0
2026-12-03 18:24:05 UTC  DONE  all conditions hold
2026-12-03 18:24:25 UTC  DONE  all conditions hold
```
