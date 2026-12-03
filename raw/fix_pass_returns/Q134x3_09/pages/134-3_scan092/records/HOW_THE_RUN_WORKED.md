# How the run worked: Q134x3_09_134-3_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_09_134-3_092

Page: cote 134-3, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 16:21:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| mine | 18 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 15 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 28 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:44 UTC  PLACES  places=25 pictures=9 his=0 placed_by_map=36
2026-12-03 16:03:51 UTC  CROP  P03 P03_c01.jpg scan_box=1437,142,1539,202 size=700x412
2026-12-03 16:03:51 UTC  CROP  P04 P04_c01.jpg scan_box=1592,140,1679,210 size=700x563
2026-12-03 16:03:51 UTC  CROP  P05 P05_c01.jpg scan_box=401,199,490,249 size=700x393
2026-12-03 16:03:52 UTC  CROP  P06 P06_c01.jpg scan_box=643,196,733,250 size=700x420
2026-12-03 16:03:52 UTC  CROP  P08 P08_c01.jpg scan_box=1270,196,1361,253 size=700x438
2026-12-03 16:03:52 UTC  CROP  P09 P09_c01.jpg scan_box=623,460,711,518 size=700x461
2026-12-03 16:03:52 UTC  CROP  P10 P10_c01.jpg scan_box=916,467,1013,517 size=700x361
2026-12-03 16:03:53 UTC  CROP  P16 P16_c01.jpg scan_box=693,972,784,1031 size=700x454
2026-12-03 16:03:53 UTC  CROP  P19 P19_c01.jpg scan_box=1510,1035,1615,1098 size=700x420
2026-12-03 16:03:53 UTC  CROP  P20 P20_c01.jpg scan_box=1049,1096,1113,1150 size=700x591
2026-12-03 16:03:53 UTC  CROP  P21 P21_c01.jpg scan_box=327,1146,421,1203 size=700x424
2026-12-03 16:03:54 UTC  CROP  P22 P22_c01.jpg scan_box=1421,1142,1557,1203 size=700x314
2026-12-03 16:03:54 UTC  CROP  P24 P24_c01.jpg scan_box=1320,1196,1421,1264 size=700x471
2026-12-03 16:03:54 UTC  CROP  P25 P25_c01.jpg scan_box=227,1410,313,1483 size=700x594
2026-12-03 16:03:54 UTC  CROP  P26 P26_c01.jpg scan_box=361,1479,462,1539 size=700x416
2026-12-03 16:03:54 UTC  CROP  P27 P27_c01.jpg scan_box=315,1582,436,1644 size=700x359
2026-12-03 16:03:54 UTC  CROP  P28 P28_c01.jpg scan_box=226,1637,330,1713 size=700x512
2026-12-03 16:03:55 UTC  CROP  P29 P29_c01.jpg scan_box=1066,1655,1174,1717 size=700x402
2026-12-03 16:03:55 UTC  CROP  P30 P30_c01.jpg scan_box=1451,1654,1525,1721 size=700x634
2026-12-03 16:03:55 UTC  CROP  P31 P31_c01.jpg scan_box=687,1715,771,1762 size=700x392
2026-12-03 16:03:55 UTC  CROP  P32 P32_c01.jpg scan_box=228,1812,315,1884 size=700x579
2026-12-03 16:03:55 UTC  CROP  P33 P33_c01.jpg scan_box=337,1882,407,1950 size=700x680
2026-12-03 16:03:56 UTC  CROP  P34 P34_c01.jpg scan_box=229,1944,317,2014 size=700x557
2026-12-03 16:03:56 UTC  CROP  P35 P35_c01.jpg scan_box=904,2011,981,2065 size=700x491
2026-12-03 16:03:56 UTC  CROP  P36 P36_c01.jpg scan_box=225,2169,318,2239 size=700x527
2026-12-03 16:08:04 UTC  READINGS  places=25 letters=25 seen_sha256=d614a3d9b7a3838de1cb0b09c2ff7919d2ff62e05fa83c380a7d33cf8f1b5a2e
2026-12-03 16:11:17 UTC  CROP  P14 P14_c01.jpg scan_box=751,837,951,925 size=700x308
2026-12-03 16:11:17 UTC  CROP  X05 X05_c01.jpg scan_box=639,543,983,635 size=700x187 on=page.jpg
2026-12-03 16:12:55 UTC  APPLY  places=25 changed=28 page_sha256=452950d33fc396939ba7fb28a7d49fd4e8326299e7dc1d6c70a3242739516923 answers_sha256=6d3dbe5b81833ccbadedff06d7d26540ea96a13cc806c7faad7f7d38e5222943 unknown_commands=0
2026-12-03 16:12:55 UTC  DONE  all conditions hold
2026-12-03 16:21:10 UTC  DONE  all conditions hold
```
