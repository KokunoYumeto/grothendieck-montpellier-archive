# How the run worked: Q45_02_45_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_02_45_012

Page: cote 45, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 14:39:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:32:13 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=24
2026-12-03 14:33:45 UTC  CROP  P01 P01_c01.jpg scan_box=736,283,835,365 size=700x580
2026-12-03 14:33:45 UTC  CROP  P01 P01_c02.jpg scan_box=1213,269,1384,356 size=700x356
2026-12-03 14:33:46 UTC  CROP  P01 P01_c03.jpg scan_box=1418,280,1571,372 size=700x421
2026-12-03 14:33:47 UTC  CROP  P02 P02_c01.jpg scan_box=795,424,1269,504 size=700x118
2026-12-03 14:33:48 UTC  CROP  P03 P03_c01.jpg scan_box=290,568,426,654 size=700x443
2026-12-03 14:33:48 UTC  CROP  P04 P04_c01.jpg scan_box=736,627,1387,705 size=700x84
2026-12-03 14:33:49 UTC  CROP  P05 P05_c01.jpg scan_box=739,913,936,1001 size=700x313
2026-12-03 14:33:50 UTC  CROP  P07 P07_c01.jpg scan_box=845,997,1009,1078 size=700x346
2026-12-03 14:33:50 UTC  CROP  P09 P09_c01.jpg scan_box=1246,1082,1389,1160 size=700x382
2026-12-03 14:33:51 UTC  CROP  P11 P11_c01.jpg scan_box=1085,1190,1219,1266 size=700x397
2026-12-03 14:33:52 UTC  CROP  P12 P12_c01.jpg scan_box=593,1306,722,1398 size=700x499
2026-12-03 14:33:53 UTC  CROP  P14 P14_c01.jpg scan_box=670,1390,818,1493 size=700x487
2026-12-03 14:33:53 UTC  CROP  P15 P15_c01.jpg scan_box=332,1498,631,1611 size=700x265
2026-12-03 14:33:54 UTC  CROP  P16 P16_c01.jpg scan_box=1436,1469,1590,1569 size=700x455
2026-12-03 14:33:55 UTC  CROP  P17 P17_c01.jpg scan_box=861,1713,1082,1784 size=700x225
2026-12-03 14:33:56 UTC  CROP  P18 P18_c01.jpg scan_box=1127,1698,1335,1791 size=700x313
2026-12-03 14:33:56 UTC  CROP  P20 P20_c01.jpg scan_box=334,1904,499,1990 size=700x365
2026-12-03 14:33:57 UTC  CROP  P22 P22_c01.jpg scan_box=832,1971,969,2056 size=700x434
2026-12-03 14:33:58 UTC  CROP  P23 P23_c01.jpg scan_box=345,2056,640,2132 size=700x180
2026-12-03 14:33:59 UTC  CROP  P24 P24_c01.jpg scan_box=1219,2032,1655,2123 size=700x146
2026-12-03 14:35:24 UTC  READINGS  places=20 letters=37 seen_sha256=ad75e6e213c9eefa77196ab2630521a07c069e4746153a192854e651b070c3a5
2026-12-03 14:36:43 UTC  CROP  P01 P01_c04.jpg scan_box=1047,290,1206,359 size=700x304
2026-12-03 14:36:43 UTC  CROP  P18 P18_c02.jpg scan_box=1297,1687,1542,1794 size=700x306
2026-12-03 14:37:57 UTC  CROP  X01 X01_c01.jpg scan_box=667,484,753,556 size=700x586 on=G01
2026-12-03 14:39:19 UTC  APPLY  places=20 changed=10 page_sha256=0a09b48c6fc9c5563106cb6633fa71048c710de39aac71a9af30c4bd7101fa97 answers_sha256=5e4c7c68a6064fb3533e185f2b17053c0a6042f04e7412796068e6a3c79c1453 unknown_commands=0
2026-12-03 14:39:19 UTC  DONE  all conditions hold
```
