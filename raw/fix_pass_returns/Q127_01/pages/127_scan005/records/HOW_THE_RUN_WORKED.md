# How the run worked: Q127_01_127_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_01_127_005

Page: cote 127, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 23 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:20 UTC  PLACES  places=31 pictures=4 his=0 placed_by_map=33
2026-12-02 08:49:44 UTC  CROP  P03 P03_c01.jpg scan_box=1042,37,1610,138 size=700x124
2026-12-02 08:49:45 UTC  CROP  P04 P04_c01.jpg scan_box=106,247,546,352 size=700x167
2026-12-02 08:49:45 UTC  CROP  P04 P04_c02.jpg scan_box=16,351,399,594 size=700x444
2026-12-02 08:49:45 UTC  CROP  P05 P05_c01.jpg scan_box=993,239,1117,312 size=700x412
2026-12-02 08:49:45 UTC  CROP  P06 P06_c01.jpg scan_box=731,323,965,398 size=700x224
2026-12-02 08:49:45 UTC  CROP  P07 P07_c01.jpg scan_box=911,392,1078,449 size=700x239
2026-12-02 08:49:45 UTC  CROP  P08 P08_c01.jpg scan_box=1146,590,1591,689 size=700x156
2026-12-02 08:49:45 UTC  CROP  P09 P09_c01.jpg scan_box=669,677,965,790 size=700x267
2026-12-02 08:49:46 UTC  CROP  P10 P10_c01.jpg scan_box=1278,663,1394,746 size=700x501
2026-12-02 08:49:46 UTC  CROP  P11 P11_c01.jpg scan_box=956,793,1173,867 size=700x239
2026-12-02 08:49:46 UTC  CROP  P12 P12_c01.jpg scan_box=1343,746,1449,822 size=700x502
2026-12-02 08:49:46 UTC  CROP  P13 P13_c01.jpg scan_box=543,895,647,1014 size=612x700
2026-12-02 08:49:46 UTC  CROP  P14 P14_c01.jpg scan_box=698,891,799,969 size=700x541
2026-12-02 08:49:47 UTC  CROP  P15 P15_c01.jpg scan_box=1114,857,1230,940 size=700x501
2026-12-02 08:49:47 UTC  CROP  P16 P16_c01.jpg scan_box=679,1055,941,1158 size=700x275
2026-12-02 08:49:47 UTC  CROP  P17 P17_c01.jpg scan_box=1062,1012,1335,1122 size=700x282
2026-12-02 08:49:47 UTC  CROP  P18 P18_c01.jpg scan_box=941,1137,1060,1224 size=700x512
2026-12-02 08:50:15 UTC  CROP  P19 P19_c01.jpg scan_box=1141,1216,1368,1326 size=700x339
2026-12-02 08:50:16 UTC  CROP  P20 P20_c01.jpg scan_box=1011,1285,1131,1397 size=700x653
2026-12-02 08:50:16 UTC  CROP  P21 P21_c01.jpg scan_box=1136,1282,1233,1367 size=700x613
2026-12-02 08:50:16 UTC  CROP  P22 P22_c01.jpg scan_box=1190,1453,1270,1522 size=700x604 on=G03
2026-12-02 08:50:16 UTC  CROP  P23 P23_c01.jpg scan_box=553,1607,736,1681 size=700x283 on=G03
2026-12-02 08:50:16 UTC  CROP  P24 P24_c01.jpg scan_box=1127,1552,1221,1610 size=700x432 on=G03
2026-12-02 08:50:17 UTC  CROP  P25 P25_c01.jpg scan_box=603,1692,727,1776 size=700x474 on=G03
2026-12-02 08:50:17 UTC  CROP  P26 P26_c01.jpg scan_box=1057,1613,1291,1701 size=700x263
2026-12-02 08:50:17 UTC  CROP  P27 P27_c01.jpg scan_box=1463,1563,1664,1664 size=700x352
2026-12-02 08:50:17 UTC  CROP  P28 P28_c01.jpg scan_box=1479,1667,1627,1750 size=700x393
2026-12-02 08:50:17 UTC  CROP  P29 P29_c01.jpg scan_box=762,1816,1074,1903 size=700x195
2026-12-02 08:50:17 UTC  CROP  P30 P30_c01.jpg scan_box=1148,1890,1237,1960 size=700x551
2026-12-02 08:50:17 UTC  CROP  P31 P31_c01.jpg scan_box=565,1996,783,2095 size=700x318
2026-12-02 08:50:18 UTC  CROP  P32 P32_c01.jpg scan_box=1128,1946,1373,2038 size=700x263
2026-12-02 08:50:18 UTC  CROP  P33 P33_c01.jpg scan_box=30,1496,285,1667 size=700x469 on=M01
2026-12-02 08:51:05 UTC  CROP  P04 P04_c03.jpg scan_box=17,167,116,399 size=299x700
2026-12-02 08:51:05 UTC  CROP  P16 P16_c02.jpg scan_box=1210,881,1652,976 size=700x150
2026-12-02 08:51:49 UTC  READINGS  places=31 letters=61 seen_sha256=b69133955fc655b4696227c25464bf9669327e12baeddd14af4841defd6283c9
2026-12-02 08:52:56 UTC  CROP  P16 P16_c03.jpg scan_box=1456,881,1650,963 size=700x296
2026-12-02 08:54:57 UTC  APPLY  places=31 changed=7 page_sha256=8778c29a3fdf07e779941eea49b5f310db7221be5308e84b31ee2f3be7655351 answers_sha256=3a5dec325c3cacabac62d2199c3ddb0d39aceddfa2006eed833fd2e1c45802dc unknown_commands=0
2026-12-02 08:54:58 UTC  DONE  all conditions hold
2026-12-02 09:07:16 UTC  APPLY  places=31 changed=7 page_sha256=e16bd9ff6b1939164f6fe8158f6cc7f1ecf4896453085a5ebf3d5d7d9d54c83b answers_sha256=a63476d64c545bd1612ef02c492143966fd578dd5f5fadc5929934c5a03e9594 unknown_commands=0
2026-12-02 09:07:16 UTC  DONE  all conditions hold
2026-12-02 09:07:49 UTC  DONE  all conditions hold
```
