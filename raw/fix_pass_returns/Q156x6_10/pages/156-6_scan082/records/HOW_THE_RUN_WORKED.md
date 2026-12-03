# How the run worked: Q156x6_10_156-6_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_10_156-6_082

Page: cote 156-6, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 12:50:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 4 |
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:35:01 UTC  PLACES  places=22 pictures=5 his=10 placed_by_map=29
2026-12-03 12:36:30 UTC  CROP  P02 P02_c01.jpg scan_box=271,571,622,725 size=700x307
2026-12-03 12:36:30 UTC  CROP  P06 P06_c01.jpg scan_box=1300,811,1535,869 size=700x173
2026-12-03 12:36:30 UTC  CROP  P08 P08_c01.jpg scan_box=518,1123,996,1218 size=700x139
2026-12-03 12:36:30 UTC  CROP  P09 P09_c01.jpg scan_box=1098,1106,1539,1199 size=700x148
2026-12-03 12:36:30 UTC  CROP  P10 P10_c01.jpg scan_box=298,1281,429,1366 size=700x454
2026-12-03 12:36:30 UTC  CROP  P11 P11_c01.jpg scan_box=1343,1218,1549,1293 size=700x255
2026-12-03 12:36:30 UTC  CROP  P12 P12_c01.jpg scan_box=427,1356,564,1441 size=700x434
2026-12-03 12:36:30 UTC  CROP  P13 P13_c01.jpg scan_box=607,1331,934,1414 size=700x178
2026-12-03 12:36:31 UTC  CROP  P14 P14_c01.jpg scan_box=959,1425,1157,1505 size=700x283
2026-12-03 12:36:31 UTC  CROP  P15 P15_c01.jpg scan_box=723,1565,857,1627 size=700x324
2026-12-03 12:36:31 UTC  CROP  P17 P17_c01.jpg scan_box=825,1697,935,1791 size=700x598
2026-12-03 12:36:31 UTC  CROP  P19 P19_c01.jpg scan_box=1010,1791,1122,1858 size=700x419
2026-12-03 12:36:31 UTC  CROP  P20 P20_c01.jpg scan_box=584,1896,900,1999 size=700x228
2026-12-03 12:36:31 UTC  CROP  P21 P21_c01.jpg scan_box=902,1853,1216,1946 size=700x207
2026-12-03 12:36:31 UTC  CROP  P22 P22_c01.jpg scan_box=1213,1850,1393,1964 size=700x443
2026-12-03 12:36:32 UTC  CROP  P23 P23_c01.jpg scan_box=1385,1850,1550,1983 size=700x564
2026-12-03 12:36:32 UTC  CROP  P24 P24_c01.jpg scan_box=754,1949,1089,2023 size=700x155
2026-12-03 12:36:32 UTC  CROP  P25 P25_c01.jpg scan_box=467,2030,613,2096 size=700x316
2026-12-03 12:36:32 UTC  CROP  P27 P27_c01.jpg scan_box=1110,1991,1390,2058 size=700x168
2026-12-03 12:36:32 UTC  CROP  P28 P28_c01.jpg scan_box=332,2112,545,2183 size=700x233
2026-12-03 12:36:32 UTC  CROP  P29 P29_c01.jpg scan_box=770,2099,887,2251 size=539x700
2026-12-03 12:36:32 UTC  CROP  P29 P29_c02.jpg scan_box=916,2102,1060,2336 size=431x700
2026-12-03 12:38:31 UTC  CROP  P24 P24_c02.jpg scan_box=989,1949,1084,2017 size=700x501 on=G04
2026-12-03 12:39:10 UTC  READINGS  places=22 letters=38 seen_sha256=d1e7cbbd6a9bc04cfe25c6829cffc8a1ebf49207f7f297535b3c10c8a10421fb
2026-12-03 12:40:26 UTC  CROP  X01 X01_c01.jpg scan_box=786,1124,1001,1224 size=700x326 on=G02
2026-12-03 12:40:26 UTC  CROP  X02 X02_c01.jpg scan_box=1395,1102,1571,1193 size=700x362 on=G02
2026-12-03 12:41:44 UTC  APPLY  places=22 changed=14 page_sha256=a8d0b1d1bd98b59ea6a76a489424845c1351d2fc0c3fbb77fa960ba1c1b55be3 answers_sha256=9959b21fb94b2ecb31df878867fa066a1a9572d020b94f8a5488173714ef11b1 unknown_commands=0
2026-12-03 12:41:44 UTC  DONE  all conditions hold
2026-12-03 12:50:32 UTC  DONE  all conditions hold
```
