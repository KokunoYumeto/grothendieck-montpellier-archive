# How the run worked: P79_22_79_228

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_22_79_228

Page: cote 79, scan 228. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:35:04 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-01 18:35:46 UTC  CROP  P01 P01_c01.jpg scan_box=398,127,565,259 size=700x553
2026-12-01 18:35:46 UTC  CROP  P02 P02_c01.jpg scan_box=857,139,981,222 size=700x469
2026-12-01 18:35:47 UTC  CROP  P05 P05_c01.jpg scan_box=751,240,903,329 size=700x410
2026-12-01 18:35:49 UTC  CROP  P09 P09_c01.jpg scan_box=300,522,418,608 size=700x510
2026-12-01 18:35:49 UTC  CROP  P10 P10_c01.jpg scan_box=1440,485,1600,571 size=700x376
2026-12-01 18:35:50 UTC  CROP  P13 P13_c01.jpg scan_box=635,667,721,730 size=700x513
2026-12-01 18:35:51 UTC  CROP  P14 P14_c01.jpg scan_box=282,853,398,948 size=700x573
2026-12-01 18:35:52 UTC  CROP  P15 P15_c01.jpg scan_box=775,856,947,943 size=700x354
2026-12-01 18:35:53 UTC  CROP  P16 P16_c01.jpg scan_box=522,1118,937,1209 size=700x153
2026-12-01 18:35:53 UTC  CROP  P16 P16_c02.jpg scan_box=1066,1089,1479,1184 size=700x161
2026-12-01 18:35:53 UTC  CROP  P17 P17_c01.jpg scan_box=451,1216,725,1307 size=700x232
2026-12-01 18:35:54 UTC  CROP  P18 P18_c01.jpg scan_box=1314,1282,1523,1359 size=700x258
2026-12-01 18:35:54 UTC  CROP  P19 P19_c01.jpg scan_box=860,1520,1115,1610 size=700x247
2026-12-01 18:35:55 UTC  CROP  P19 P19_c02.jpg scan_box=678,1601,1352,1719 size=700x123
2026-12-01 18:35:55 UTC  CROP  P20 P20_c01.jpg scan_box=597,1784,1158,1904 size=700x150
2026-12-01 18:35:56 UTC  CROP  P21 P21_c01.jpg scan_box=296,1879,581,1977 size=700x241
2026-12-01 18:35:56 UTC  CROP  P23 P23_c01.jpg scan_box=629,1994,991,2130 size=700x263
2026-12-01 18:35:56 UTC  CROP  P23 P23_c02.jpg scan_box=1337,2063,1562,2164 size=700x314
2026-12-01 18:36:28 UTC  CROP  P18 P18_c02.jpg scan_box=279,1322,489,1400 size=700x260
2026-12-01 18:36:29 UTC  CROP  P11 P11_c01.jpg scan_box=788,614,892,689 size=700x505
2026-12-01 18:36:29 UTC  CROP  P03 P03_c01.jpg scan_box=1123,158,1230,209 size=700x334
2026-12-01 18:36:31 UTC  CROP  P19 P19_c03.jpg scan_box=442,1563,755,1721 size=700x353
2026-12-01 18:37:54 UTC  READINGS  places=17 letters=32 seen_sha256=9f7190a09583a925d4f3b6960b78aac5e16c6493d5ffff2faa00a5b004f0f2fa
2026-12-01 18:40:02 UTC  APPLY  places=17 changed=6 page_sha256=f1b1b8d6ff185e18dcedbe9f667d0fcdfc2699725a35d3742b6589e1231086e4 answers_sha256=600b949c8be085f2a22550a95573ba8e7210762e06de98876e580ea17415f708 unknown_commands=0
2026-12-01 18:40:03 UTC  DONE  all conditions hold
```
