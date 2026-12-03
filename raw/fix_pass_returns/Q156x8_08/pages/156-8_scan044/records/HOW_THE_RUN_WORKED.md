# How the run worked: Q156x8_08_156-8_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_08_156-8_044

Page: cote 156-8, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 12:58:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:48:27 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=28
2026-12-03 12:49:50 UTC  CROP  P01 P01_c01.jpg scan_box=472,130,1087,250 size=700x137
2026-12-03 12:49:50 UTC  CROP  P02 P02_c01.jpg scan_box=687,241,748,307 size=647x700
2026-12-03 12:49:51 UTC  CROP  P03 P03_c01.jpg scan_box=761,247,1071,309 size=700x140
2026-12-03 12:49:51 UTC  CROP  P04 P04_c01.jpg scan_box=1200,185,1559,292 size=700x209
2026-12-03 12:49:51 UTC  CROP  P05 P05_c01.jpg scan_box=590,318,805,373 size=700x179
2026-12-03 12:49:51 UTC  CROP  P06 P06_c01.jpg scan_box=643,389,870,508 size=700x367
2026-12-03 12:49:51 UTC  CROP  P06 P06_c02.jpg scan_box=912,376,1444,500 size=700x163
2026-12-03 12:49:51 UTC  CROP  P07 P07_c01.jpg scan_box=493,500,677,581 size=700x308
2026-12-03 12:49:51 UTC  CROP  P08 P08_c01.jpg scan_box=742,523,1169,662 size=700x228 on=G02
2026-12-03 12:49:52 UTC  CROP  P08 P08_c02.jpg scan_box=1220,513,1559,640 size=700x262 on=G02
2026-12-03 12:49:52 UTC  CROP  P09 P09_c01.jpg scan_box=856,663,1187,788 size=700x264
2026-12-03 12:49:52 UTC  CROP  P10 P10_c01.jpg scan_box=684,790,853,904 size=700x472
2026-12-03 12:49:52 UTC  CROP  P11 P11_c01.jpg scan_box=376,909,765,988 size=700x142 on=G04
2026-12-03 12:49:52 UTC  CROP  P12 P12_c01.jpg scan_box=804,880,1224,1003 size=700x205 on=G03
2026-12-03 12:49:52 UTC  CROP  P14 P14_c01.jpg scan_box=693,1006,797,1096 size=700x606
2026-12-03 12:49:53 UTC  CROP  P15 P15_c01.jpg scan_box=811,1065,1429,1172 size=700x121
2026-12-03 12:51:11 UTC  CROP  P16 P16_c01.jpg scan_box=783,1210,1082,1372 size=700x379 on=G04
2026-12-03 12:51:11 UTC  CROP  P17 P17_c01.jpg scan_box=625,1708,1202,1795 size=700x106
2026-12-03 12:51:11 UTC  CROP  P20 P20_c01.jpg scan_box=347,2007,485,2069 size=700x314
2026-12-03 12:51:11 UTC  CROP  P21 P21_c01.jpg scan_box=340,2062,470,2151 size=700x479
2026-12-03 12:51:11 UTC  CROP  P23 P23_c01.jpg scan_box=682,2039,1218,2124 size=700x111
2026-12-03 12:51:11 UTC  CROP  P23 P23_c02.jpg scan_box=1228,1980,1653,2080 size=700x165
2026-12-03 12:51:12 UTC  CROP  P25 P25_c01.jpg scan_box=1069,2153,1296,2227 size=700x228
2026-12-03 12:51:12 UTC  CROP  P27 P27_c01.jpg scan_box=804,2265,991,2333 size=700x255
2026-12-03 12:51:12 UTC  CROP  P28 P28_c01.jpg scan_box=995,2261,1401,2330 size=700x119
2026-12-03 12:51:12 UTC  CROP  P30 P30_c01.jpg scan_box=1145,1187,1650,1578 size=700x542 on=G04
2026-12-03 12:51:12 UTC  CROP  P31 P31_c01.jpg scan_box=911,1212,1057,1510 size=343x700 on=G04
2026-12-03 12:52:27 UTC  READINGS  places=23 letters=44 seen_sha256=9f6a2f79fbd4296d5ddfc4192e63014df0db17554dc47a8255ab586cba9311f3
2026-12-03 12:53:29 UTC  CROP  P30 P30_c02.jpg scan_box=72,1280,298,1397 size=700x362 on=G04
2026-12-03 12:53:29 UTC  CROP  P31 P31_c02.jpg scan_box=1239,1360,1641,1565 size=700x357 on=G04
2026-12-03 12:56:13 UTC  CROP  X01 X01_c01.jpg scan_box=897,243,1105,311 size=700x229 on=G01
2026-12-03 12:56:13 UTC  CROP  X02 X02_c01.jpg scan_box=557,571,651,623 size=700x387 on=G02
2026-12-03 12:58:52 UTC  APPLY  places=23 changed=16 page_sha256=5c8d3fdaf4a1eb53b2fdd26d15fb5e8e3ec89af005465d7bd7fb3a1819e88f97 answers_sha256=e139c54c239f759fa30fb19782a8b38248fa1804e849e7fad34782a74ee95ca8 unknown_commands=0
2026-12-03 12:58:52 UTC  DONE  all conditions hold
```
