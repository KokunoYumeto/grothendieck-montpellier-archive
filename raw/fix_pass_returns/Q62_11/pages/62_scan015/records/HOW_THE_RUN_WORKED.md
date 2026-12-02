# How the run worked: Q62_11_62_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_11_62_015

Page: cote 62, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:50 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=20
2026-12-02 11:55:43 UTC  CROP  P01 P01_c01.jpg scan_box=942,183,1092,269 size=700x401
2026-12-02 11:55:43 UTC  CROP  P04 P04_c01.jpg scan_box=1252,329,1556,416 size=700x200
2026-12-02 11:55:43 UTC  CROP  P05 P05_c01.jpg scan_box=735,466,873,524 size=700x294
2026-12-02 11:55:43 UTC  CROP  P06 P06_c01.jpg scan_box=278,567,365,633 size=700x531
2026-12-02 11:55:43 UTC  CROP  P07 P07_c01.jpg scan_box=1239,540,1372,612 size=700x379
2026-12-02 11:55:43 UTC  CROP  P10 P10_c01.jpg scan_box=338,797,788,934 size=700x213
2026-12-02 11:55:44 UTC  CROP  P11 P11_c01.jpg scan_box=1027,803,1369,886 size=700x170
2026-12-02 11:55:44 UTC  CROP  P12 P12_c01.jpg scan_box=1496,784,1580,851 size=700x558
2026-12-02 11:55:44 UTC  CROP  P13 P13_c01.jpg scan_box=296,945,539,1028 size=700x239
2026-12-02 11:55:44 UTC  CROP  P14 P14_c01.jpg scan_box=1270,888,1348,963 size=700x673
2026-12-02 11:55:44 UTC  CROP  P15 P15_c01.jpg scan_box=743,1004,859,1075 size=700x428
2026-12-02 11:55:45 UTC  CROP  P16 P16_c01.jpg scan_box=1012,988,1327,1057 size=700x153
2026-12-02 11:55:45 UTC  CROP  P17 P17_c01.jpg scan_box=371,1074,468,1150 size=700x548
2026-12-02 11:55:45 UTC  CROP  P17 P17_c02.jpg scan_box=438,1073,652,1165 size=700x301
2026-12-02 11:55:45 UTC  CROP  P18 P18_c01.jpg scan_box=1283,1100,1518,1166 size=700x197
2026-12-02 11:55:45 UTC  CROP  P19 P19_c01.jpg scan_box=429,1197,559,1281 size=700x452
2026-12-02 11:55:46 UTC  CROP  P20 P20_c01.jpg scan_box=1020,1295,1384,1363 size=700x131
2026-12-02 11:58:54 UTC  READINGS  places=20 letters=38 seen_sha256=a73118356935e711f533b90d219e5a2da596888182e8ca5c51d2423217002d6c
2026-12-02 12:01:08 UTC  CROP  P03 P03_c01.jpg scan_box=647,270,814,363 size=700x390
2026-12-02 12:01:08 UTC  CROP  P15 P15_c02.jpg scan_box=427,1025,690,1094 size=700x184
2026-12-02 12:01:08 UTC  CROP  X01 X01_c01.jpg scan_box=1114,710,1267,774 size=700x293 on=G02
2026-12-02 12:03:54 UTC  APPLY  places=20 changed=6 page_sha256=53b6451af82c637bc115b3afba282df2d93d9c3148880ec7d48993586f3f1954 answers_sha256=2dff6d2fa22045927b2227a4c1b79d02bff7a74e917ccf657dbf8ae6fbef7335 unknown_commands=0
2026-12-02 12:03:54 UTC  DONE  all conditions hold
2026-12-02 12:21:31 UTC  DONE  all conditions hold
```
