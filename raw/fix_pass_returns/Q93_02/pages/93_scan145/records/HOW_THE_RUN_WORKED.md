# How the run worked: Q93_02_93_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_02_93_145

Page: cote 93, scan 145. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 27 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 29 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:47:25 UTC  PLACES  places=38 pictures=5 his=0 placed_by_map=42
2026-12-02 08:49:12 UTC  CROP  P02 P02_c01.jpg scan_box=1149,174,1239,234 size=700x467
2026-12-02 08:49:12 UTC  CROP  P03 P03_c01.jpg scan_box=268,275,403,342 size=700x347
2026-12-02 08:49:12 UTC  CROP  P04 P04_c01.jpg scan_box=1350,258,1614,345 size=700x231
2026-12-02 08:49:12 UTC  CROP  P04 P04_c02.jpg scan_box=592,362,790,428 size=700x233
2026-12-02 08:49:12 UTC  CROP  P05 P05_c01.jpg scan_box=1254,441,1361,520 size=700x517
2026-12-02 08:49:12 UTC  CROP  P06 P06_c01.jpg scan_box=234,679,319,766 size=684x700
2026-12-02 08:49:13 UTC  CROP  P07 P07_c01.jpg scan_box=487,638,925,734 size=700x153
2026-12-02 08:49:13 UTC  CROP  P08 P08_c01.jpg scan_box=1383,577,1658,709 size=700x336
2026-12-02 08:49:13 UTC  CROP  P08 P08_c02.jpg scan_box=249,753,738,848 size=700x136
2026-12-02 08:49:13 UTC  CROP  P09 P09_c01.jpg scan_box=1143,747,1230,836 size=684x700
2026-12-02 08:49:13 UTC  CROP  P10 P10_c01.jpg scan_box=254,906,489,997 size=700x271
2026-12-02 08:49:13 UTC  CROP  P11 P11_c01.jpg scan_box=801,976,894,1048 size=700x542
2026-12-02 08:49:13 UTC  CROP  P12 P12_c01.jpg scan_box=1513,876,1660,1001 size=700x595
2026-12-02 08:49:14 UTC  CROP  P13 P13_c01.jpg scan_box=278,1106,532,1188 size=700x226
2026-12-02 08:49:14 UTC  CROP  P14 P14_c01.jpg scan_box=557,1091,703,1165 size=700x355
2026-12-02 08:49:14 UTC  CROP  P15 P15_c01.jpg scan_box=733,1081,885,1167 size=700x396
2026-12-02 08:49:14 UTC  CROP  P17 P17_c01.jpg scan_box=274,1207,324,1303 size=365x700
2026-12-02 08:49:14 UTC  CROP  P18 P18_c01.jpg scan_box=697,1162,887,1256 size=700x346
2026-12-02 08:49:14 UTC  CROP  P19 P19_c01.jpg scan_box=284,1310,468,1369 size=700x224
2026-12-02 08:49:14 UTC  CROP  P20 P20_c01.jpg scan_box=479,1287,639,1367 size=700x350
2026-12-02 08:49:15 UTC  CROP  P21 P21_c01.jpg scan_box=696,1245,1150,1345 size=700x154
2026-12-02 08:49:15 UTC  CROP  P22 P22_c01.jpg scan_box=571,1378,682,1453 size=700x473
2026-12-02 08:49:15 UTC  CROP  P24 P24_c01.jpg scan_box=274,1484,492,1551 size=700x215
2026-12-02 08:49:15 UTC  CROP  P25 P25_c01.jpg scan_box=336,1535,843,1627 size=700x127
2026-12-02 08:49:15 UTC  CROP  P25 P25_c02.jpg scan_box=821,1483,1245,1604 size=700x200
2026-12-02 08:49:15 UTC  CROP  P26 P26_c01.jpg scan_box=588,1628,667,1678 size=700x443
2026-12-02 08:49:15 UTC  CROP  P27 P27_c01.jpg scan_box=1058,1589,1138,1651 size=700x542
2026-12-02 08:49:16 UTC  CROP  P28 P28_c01.jpg scan_box=419,1661,759,1737 size=700x156 on=G05
2026-12-02 08:49:16 UTC  CROP  P29 P29_c01.jpg scan_box=624,1733,1133,1807 size=700x102
2026-12-02 08:49:16 UTC  CROP  P30 P30_c01.jpg scan_box=639,1793,967,1876 size=700x177
2026-12-02 08:49:16 UTC  CROP  P31 P31_c01.jpg scan_box=1047,1784,1260,1856 size=700x237
2026-12-02 08:49:16 UTC  CROP  P32 P32_c01.jpg scan_box=596,1863,921,1946 size=700x179
2026-12-02 08:49:16 UTC  CROP  P33 P33_c01.jpg scan_box=1234,1857,1314,1946 size=629x700
2026-12-02 08:49:16 UTC  CROP  P34 P34_c01.jpg scan_box=413,1960,530,2032 size=700x431
2026-12-02 08:49:17 UTC  CROP  P35 P35_c01.jpg scan_box=656,1938,997,2009 size=700x146
2026-12-02 08:49:17 UTC  CROP  P38 P38_c01.jpg scan_box=968,1986,1017,2052 size=520x700
2026-12-02 08:49:17 UTC  CROP  P40 P40_c01.jpg scan_box=300,2055,454,2116 size=700x277
2026-12-02 08:49:17 UTC  CROP  P41 P41_c01.jpg scan_box=668,2052,720,2115 size=578x700
2026-12-02 08:49:17 UTC  CROP  P42 P42_c01.jpg scan_box=1023,2026,1334,2098 size=700x162
2026-12-02 08:49:17 UTC  CROP  P43 P43_c01.jpg scan_box=23,670,293,910 size=700x622 on=G02
2026-12-02 08:49:18 UTC  CROP  P44 P44_c01.jpg scan_box=11,2006,137,2132 size=700x700 on=page.jpg
2026-12-02 08:51:14 UTC  READINGS  places=38 letters=75 seen_sha256=a649e1157e01263726ac4490a3cf907215a10e2d8bced89cb8e7fd0f76f4071a
2026-12-02 08:53:39 UTC  CROP  P04 P04_c03.jpg scan_box=277,364,476,434 size=700x246
2026-12-02 08:53:39 UTC  CROP  P22 P22_c02.jpg scan_box=662,1380,790,1451 size=700x388
2026-12-02 08:53:39 UTC  CROP  P44 P44_c02.jpg scan_box=28,695,274,841 size=700x415 on=G02
2026-12-02 08:57:10 UTC  APPLY  places=38 changed=9 page_sha256=2704ee67362634727132cf85a002d3ae802e7111fa1aade573cdc3d6e82e470a answers_sha256=6f157fc798af51f22a40b26c840781f72d412b4c43998c2bbf8bf3fc4522a351 unknown_commands=0
2026-12-02 08:57:10 UTC  DONE  all conditions hold
2026-12-02 09:04:56 UTC  DONE  all conditions hold
```
