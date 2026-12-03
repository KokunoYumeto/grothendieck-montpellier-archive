# How the run worked: Q156x7_20_156-7_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_20_156-7_109

Page: cote 156-7, scan 109. Written by tools/done.py from out/progress.log, 2026-12-03 12:39:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 12 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 11 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:31:26 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=25
2026-12-03 12:32:03 UTC  CROP  P01 P01_c01.jpg scan_box=641,192,914,272 size=700x205
2026-12-03 12:32:03 UTC  CROP  P02 P02_c01.jpg scan_box=983,577,1105,664 size=700x499
2026-12-03 12:32:03 UTC  CROP  P03 P03_c01.jpg scan_box=1174,578,1487,685 size=700x239
2026-12-03 12:32:04 UTC  CROP  P04 P04_c01.jpg scan_box=1087,689,1293,772 size=700x282
2026-12-03 12:32:04 UTC  CROP  P05 P05_c01.jpg scan_box=1338,673,1657,773 size=700x219
2026-12-03 12:32:05 UTC  CROP  P07 P07_c01.jpg scan_box=792,1018,1163,1155 size=700x258
2026-12-03 12:32:05 UTC  CROP  P09 P09_c01.jpg scan_box=689,1298,827,1396 size=700x497
2026-12-03 12:32:05 UTC  CROP  P10 P10_c01.jpg scan_box=869,1292,1028,1386 size=700x414
2026-12-03 12:32:06 UTC  CROP  P11 P11_c01.jpg scan_box=295,1442,534,1532 size=700x264
2026-12-03 12:32:06 UTC  CROP  P12 P12_c01.jpg scan_box=757,1392,962,1491 size=700x338
2026-12-03 12:32:06 UTC  CROP  P13 P13_c01.jpg scan_box=1028,1383,1198,1473 size=700x371
2026-12-03 12:32:07 UTC  CROP  P14 P14_c01.jpg scan_box=1345,1353,1554,1455 size=700x342
2026-12-03 12:32:07 UTC  CROP  P17 P17_c01.jpg scan_box=1272,1559,1416,1641 size=700x399
2026-12-03 12:32:08 UTC  CROP  P18 P18_c01.jpg scan_box=902,1746,1176,1847 size=700x258
2026-12-03 12:32:08 UTC  CROP  P19 P19_c01.jpg scan_box=313,1913,594,1993 size=700x199
2026-12-03 12:32:08 UTC  CROP  P20 P20_c01.jpg scan_box=630,1880,732,1971 size=700x625
2026-12-03 12:32:09 UTC  CROP  P22 P22_c01.jpg scan_box=1451,2024,1603,2094 size=700x322
2026-12-03 12:32:09 UTC  CROP  P23 P23_c01.jpg scan_box=653,2151,804,2244 size=700x431
2026-12-03 12:32:10 UTC  CROP  P24 P24_c01.jpg scan_box=1234,2108,1491,2206 size=700x267
2026-12-03 12:32:10 UTC  CROP  P25 P25_c01.jpg scan_box=747,2193,1271,2314 size=700x162
2026-12-03 12:33:43 UTC  CROP  P08 P08_c01.jpg scan_box=578,1181,746,1277 size=700x400
2026-12-03 12:33:43 UTC  CROP  P21 P21_c01.jpg scan_box=303,2088,481,2181 size=700x366
2026-12-03 12:33:44 UTC  CROP  P24 P24_c02.jpg scan_box=318,2239,476,2318 size=700x350
2026-12-03 12:33:44 UTC  CROP  P06 P06_c01.jpg scan_box=1419,772,1634,862 size=700x293
2026-12-03 12:34:30 UTC  READINGS  places=25 letters=48 seen_sha256=f10bc9a126adae279e07b4ef18e57ab59240740c638a260d29f898b2c085f0b3
2026-12-03 12:34:55 UTC  CROP  X01 X01_c01.jpg scan_box=602,11,806,131 size=700x412 on=page.jpg
2026-12-03 12:34:55 UTC  CROP  X02 X02_c01.jpg scan_box=566,362,869,494 size=700x305 on=page.jpg
2026-12-03 12:34:56 UTC  CROP  X03 X03_c01.jpg scan_box=1317,1231,1604,1330 size=700x241 on=G03
2026-12-03 12:39:02 UTC  APPLY  places=25 changed=19 page_sha256=106a0bae73f5b5a12ea8aa3cdd6a3914eb54dfba4bbc1673518e7f0916f42275 answers_sha256=7f97008ce9c39a60e334d99c6549cbf345393eb265e4ee6ae2650bd50c6fe9b8 unknown_commands=0
2026-12-03 12:39:03 UTC  DONE  all conditions hold
2026-12-03 12:39:50 UTC  DONE  all conditions hold
```
