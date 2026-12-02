# How the run worked: Q121_01_121_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_01_121_006

Page: cote 121, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 11 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:56 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=50
2026-12-02 08:58:33 UTC  CROP  P01 P01_c01.jpg scan_box=584,76,922,197 size=700x251
2026-12-02 08:58:33 UTC  CROP  P02 P02_c01.jpg scan_box=1098,112,1190,206 size=685x700
2026-12-02 08:58:33 UTC  CROP  P03 P03_c01.jpg scan_box=1318,114,1637,205 size=700x200
2026-12-02 08:58:34 UTC  CROP  P05 P05_c01.jpg scan_box=303,272,487,352 size=700x304
2026-12-02 08:58:34 UTC  CROP  P07 P07_c01.jpg scan_box=715,337,830,426 size=700x542
2026-12-02 08:58:34 UTC  CROP  P08 P08_c01.jpg scan_box=945,361,1074,433 size=700x391
2026-12-02 08:58:34 UTC  CROP  P09 P09_c01.jpg scan_box=1116,348,1259,437 size=700x436
2026-12-02 08:58:34 UTC  CROP  P10 P10_c01.jpg scan_box=1271,356,1389,430 size=700x439
2026-12-02 08:58:34 UTC  CROP  P13 P13_c01.jpg scan_box=542,655,614,728 size=690x700
2026-12-02 08:58:34 UTC  CROP  P14 P14_c01.jpg scan_box=1334,709,1410,790 size=657x700
2026-12-02 08:58:35 UTC  CROP  P15 P15_c01.jpg scan_box=623,824,801,892 size=700x267
2026-12-02 08:58:35 UTC  CROP  P16 P16_c01.jpg scan_box=245,903,320,989 size=610x700
2026-12-02 08:58:35 UTC  CROP  P17 P17_c01.jpg scan_box=638,936,716,1011 size=700x673
2026-12-02 08:58:35 UTC  CROP  P18 P18_c01.jpg scan_box=814,1033,1014,1107 size=700x259
2026-12-02 08:58:35 UTC  CROP  P19 P19_c01.jpg scan_box=1399,999,1646,1080 size=700x230
2026-12-02 08:58:35 UTC  CROP  P22 P22_c01.jpg scan_box=1256,1247,1322,1325 size=592x700
2026-12-02 08:58:36 UTC  CROP  P25 P25_c01.jpg scan_box=1209,1394,1587,1489 size=700x176
2026-12-02 08:58:36 UTC  CROP  P25 P25_c02.jpg scan_box=272,1417,545,1499 size=700x210
2026-12-02 08:58:36 UTC  CROP  P26 P26_c01.jpg scan_box=516,1496,606,1575 size=700x614
2026-12-02 08:58:36 UTC  CROP  P27 P27_c01.jpg scan_box=646,1485,949,1571 size=700x199
2026-12-02 08:58:36 UTC  CROP  P28 P28_c01.jpg scan_box=952,1485,1077,1568 size=700x465
2026-12-02 08:58:36 UTC  CROP  P31 P31_c01.jpg scan_box=421,1681,618,1748 size=700x238
2026-12-02 08:58:36 UTC  CROP  P32 P32_c01.jpg scan_box=1196,1667,1484,1745 size=700x190
2026-12-02 08:58:37 UTC  CROP  P33 P33_c01.jpg scan_box=757,1736,823,1824 size=525x700
2026-12-02 08:58:37 UTC  CROP  P35 P35_c01.jpg scan_box=1368,1737,1647,1830 size=700x233
2026-12-02 08:58:37 UTC  CROP  P37 P37_c01.jpg scan_box=782,1835,1010,1914 size=700x243
2026-12-02 08:58:37 UTC  CROP  P38 P38_c01.jpg scan_box=1173,1812,1506,1869 size=700x120
2026-12-02 08:58:37 UTC  CROP  P40 P40_c01.jpg scan_box=445,1946,608,2027 size=700x348
2026-12-02 08:58:37 UTC  CROP  P41 P41_c01.jpg scan_box=449,2049,540,2132 size=700x638
2026-12-02 08:58:37 UTC  CROP  P44 P44_c01.jpg scan_box=430,2153,531,2220 size=700x464
2026-12-02 08:58:38 UTC  CROP  P47 P47_c01.jpg scan_box=1321,2106,1437,2191 size=700x513
2026-12-02 08:58:38 UTC  CROP  P50 P50_c01.jpg scan_box=1511,2253,1655,2331 size=700x379
2026-12-02 09:00:24 UTC  READINGS  places=31 letters=61 seen_sha256=796340e6cc81aa3eab77e441239af38adb53dbfd0cc519613f027a4969c36c35
2026-12-02 09:01:05 UTC  CROP  P03 P03_c02.jpg scan_box=222,174,1060,229 size=700x46
2026-12-02 09:01:05 UTC  CROP  P02 P02_c02.jpg scan_box=1159,42,1520,127 size=700x165
2026-12-02 09:02:10 UTC  CROP  X01 X01_c01.jpg scan_box=252,211,402,279 size=700x317 on=G01
2026-12-02 09:02:11 UTC  CROP  X02 X02_c01.jpg scan_box=1157,1482,1223,1567 size=544x700 on=G04
2026-12-02 09:05:26 UTC  APPLY  places=31 changed=17 page_sha256=141441e116dca2813e31cf35bb369b08383ba71c9610986dec288fdb9b29c176 answers_sha256=bca2f12ad300041f4b921c6141cdc8b3c877ecfe847dfc64a6f6ce75670d521b unknown_commands=0
2026-12-02 09:05:26 UTC  DONE  all conditions hold
2026-12-02 09:25:40 UTC  APPLY  places=31 changed=17 page_sha256=3dc33a13af921870839bb3a8720ad14fd2a368360cb1cdc9559dd3bfe16fa465 answers_sha256=db903ed637801ea0b98fcb1a20b8c44d3b63570f2fdd9795c2815639b3f8a3b2 unknown_commands=0
2026-12-02 09:25:40 UTC  DONE  all conditions hold
2026-12-02 09:30:30 UTC  APPLY  places=31 changed=17 page_sha256=3dc33a13af921870839bb3a8720ad14fd2a368360cb1cdc9559dd3bfe16fa465 answers_sha256=689773379796158af4fd11277f7b960ea127e36e9b1835b5f95a7d1a841418b9 unknown_commands=0
2026-12-02 09:30:30 UTC  DONE  all conditions hold
2026-12-02 09:32:13 UTC  DONE  all conditions hold
```
