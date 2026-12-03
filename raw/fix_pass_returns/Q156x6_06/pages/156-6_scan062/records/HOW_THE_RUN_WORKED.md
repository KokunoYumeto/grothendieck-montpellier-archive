# How the run worked: Q156x6_06_156-6_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_06_156-6_062

Page: cote 156-6, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 12:17:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:10:00 UTC  PLACES  places=23 pictures=4 his=10 placed_by_map=23
2026-12-03 12:11:16 UTC  CROP  P01 P01_c01.jpg scan_box=592,243,776,339 size=700x365
2026-12-03 12:11:16 UTC  CROP  P02 P02_c01.jpg scan_box=981,229,1094,311 size=700x508
2026-12-03 12:11:16 UTC  CROP  P03 P03_c01.jpg scan_box=721,437,834,521 size=700x520
2026-12-03 12:11:16 UTC  CROP  P04 P04_c01.jpg scan_box=1001,867,1297,964 size=700x229
2026-12-03 12:11:16 UTC  CROP  P05 P05_c01.jpg scan_box=1034,972,1266,1073 size=700x305
2026-12-03 12:11:17 UTC  CROP  P07 P07_c01.jpg scan_box=458,1321,671,1402 size=700x266
2026-12-03 12:11:17 UTC  CROP  P07 P07_c02.jpg scan_box=841,1287,1036,1375 size=700x316
2026-12-03 12:11:17 UTC  CROP  P08 P08_c01.jpg scan_box=1139,1267,1493,1340 size=700x144
2026-12-03 12:11:17 UTC  CROP  P09 P09_c01.jpg scan_box=561,1390,1042,1479 size=700x130
2026-12-03 12:11:17 UTC  CROP  P10 P10_c01.jpg scan_box=1275,1297,1609,1395 size=700x205
2026-12-03 12:11:17 UTC  CROP  P11 P11_c01.jpg scan_box=297,1488,550,1587 size=700x274
2026-12-03 12:11:17 UTC  CROP  P12 P12_c01.jpg scan_box=648,1479,859,1572 size=700x309
2026-12-03 12:11:18 UTC  CROP  P13 P13_c01.jpg scan_box=830,1681,1329,1807 size=700x177
2026-12-03 12:11:18 UTC  CROP  P15 P15_c01.jpg scan_box=887,1809,1000,1914 size=700x650
2026-12-03 12:11:18 UTC  CROP  P16 P16_c01.jpg scan_box=1383,1802,1561,1937 size=700x531
2026-12-03 12:11:18 UTC  CROP  P17 P17_c01.jpg scan_box=1343,1923,1571,2001 size=700x239
2026-12-03 12:11:18 UTC  CROP  P18 P18_c01.jpg scan_box=485,2041,733,2133 size=700x260
2026-12-03 12:11:18 UTC  CROP  P19 P19_c01.jpg scan_box=892,2045,992,2136 size=700x637
2026-12-03 12:11:19 UTC  CROP  P20 P20_c01.jpg scan_box=471,2145,685,2240 size=700x311
2026-12-03 12:11:19 UTC  CROP  P21 P21_c01.jpg scan_box=880,2127,1053,2230 size=700x417
2026-12-03 12:11:19 UTC  CROP  P22 P22_c01.jpg scan_box=1069,2127,1150,2207 size=700x691
2026-12-03 12:11:19 UTC  CROP  P23 P23_c01.jpg scan_box=1461,2121,1559,2205 size=700x600 on=G04
2026-12-03 12:11:19 UTC  CROP  P24 P24_c01.jpg scan_box=1543,2118,1613,2210 size=533x700
2026-12-03 12:11:19 UTC  CROP  P25 P25_c01.jpg scan_box=7,1273,292,1641 size=542x700
2026-12-03 12:12:57 UTC  CROP  P17 P17_c02.jpg scan_box=306,2055,452,2137 size=700x393 on=G04
2026-12-03 12:13:45 UTC  READINGS  places=23 letters=43 seen_sha256=9077a19fcf23b7352d664ad04d65d90a0d4ba4f43ecd80a818cf59f476c7a85b
2026-12-03 12:17:11 UTC  APPLY  places=23 changed=12 page_sha256=39de81436c83ebce3fbd7e8a6a32b233f27b6c9ef67a77b474084f39036954c6 answers_sha256=75aaa38dab29ae0b67de974329b4fe3a7631868b64105c225535f4867f8813d4 unknown_commands=0
2026-12-03 12:17:11 UTC  DONE  all conditions hold
```
