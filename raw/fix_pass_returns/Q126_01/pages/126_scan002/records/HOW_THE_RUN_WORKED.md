# How the run worked: Q126_01_126_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_01_126_002

Page: cote 126, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: P08 (none (G02 x0.81)).

## The log

```
2026-12-02 09:16:25 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=33
2026-12-02 09:18:39 UTC  CROP  P02 P02_c01.jpg scan_box=539,55,613,132 size=673x700
2026-12-02 09:18:40 UTC  CROP  P03 P03_c01.jpg scan_box=1135,66,1605,149 size=700x124
2026-12-02 09:18:40 UTC  CROP  P04 P04_c01.jpg scan_box=1210,15,1667,262 size=700x378
2026-12-02 09:18:40 UTC  CROP  P05 P05_c01.jpg scan_box=564,256,755,354 size=700x359
2026-12-02 09:18:40 UTC  CROP  P07 P07_c01.jpg scan_box=490,516,965,611 size=700x140
2026-12-02 09:18:40 UTC  CROP  P09 P09_c01.jpg scan_box=530,622,729,709 size=700x306
2026-12-02 09:18:40 UTC  CROP  P11 P11_c01.jpg scan_box=229,717,620,826 size=700x195
2026-12-02 09:18:40 UTC  CROP  P12 P12_c01.jpg scan_box=660,715,901,809 size=700x273
2026-12-02 09:18:41 UTC  CROP  P13 P13_c01.jpg scan_box=1284,715,1564,800 size=700x212
2026-12-02 09:18:41 UTC  CROP  P14 P14_c01.jpg scan_box=748,943,833,990 size=700x387
2026-12-02 09:18:41 UTC  CROP  P15 P15_c01.jpg scan_box=890,911,1087,1010 size=700x352
2026-12-02 09:18:41 UTC  CROP  P18 P18_c01.jpg scan_box=1206,1021,1341,1091 size=700x363
2026-12-02 09:18:41 UTC  CROP  P20 P20_c01.jpg scan_box=306,1420,473,1508 size=700x369
2026-12-02 09:18:41 UTC  CROP  P21 P21_c01.jpg scan_box=581,1348,856,1439 size=700x232
2026-12-02 09:18:41 UTC  CROP  P24 P24_c01.jpg scan_box=908,1520,1013,1609 size=700x593
2026-12-02 09:18:42 UTC  CROP  P25 P25_c01.jpg scan_box=630,1658,959,1732 size=700x157
2026-12-02 09:18:42 UTC  CROP  P27 P27_c01.jpg scan_box=850,1905,1111,1981 size=700x204
2026-12-02 09:18:42 UTC  CROP  P29 P29_c01.jpg scan_box=1210,1882,1404,1976 size=700x339
2026-12-02 09:18:42 UTC  CROP  P29 P29_c02.jpg scan_box=1405,1880,1633,1973 size=700x286
2026-12-02 09:18:42 UTC  CROP  P30 P30_c01.jpg scan_box=1368,1979,1630,2042 size=700x168
2026-12-02 09:18:42 UTC  CROP  P32 P32_c01.jpg scan_box=834,2049,1036,2134 size=700x295
2026-12-02 09:18:43 UTC  CROP  P33 P33_c01.jpg scan_box=1046,2069,1229,2129 size=700x230
2026-12-02 09:18:43 UTC  CROP  P35 P35_c01.jpg scan_box=42,1275,149,1896 size=121x700 on=page.jpg
2026-12-02 09:18:43 UTC  CROP  P35 P35_c02.jpg scan_box=84,880,211,1302 size=211x700 on=page.jpg
2026-12-02 09:18:43 UTC  CROP  P36 P36_c01.jpg scan_box=141,1302,310,1900 size=198x700 on=page.jpg
2026-12-02 09:18:43 UTC  CROP  P36 P36_c02.jpg scan_box=156,811,302,1302 size=208x700 on=page.jpg
2026-12-02 09:18:43 UTC  CROP  P36 P36_c03.jpg scan_box=61,398,256,839 size=310x700 on=page.jpg
2026-12-02 09:20:30 UTC  CROP  P05 P05_c02.jpg scan_box=990,325,1134,387 size=700x301
2026-12-02 09:20:30 UTC  CROP  P27 P27_c02.jpg scan_box=626,1896,849,1987 size=700x286
2026-12-02 09:20:30 UTC  CROP  P35 P35_c03.jpg scan_box=19,1727,302,1980 size=700x626 on=page.jpg
2026-12-02 09:20:30 UTC  CROP  P35 P35_c04.jpg scan_box=1219,138,1664,258 size=700x189 on=G01
2026-12-02 09:20:30 UTC  CROP  P36 P36_c04.jpg scan_box=133,911,283,1386 size=221x700 on=page.jpg
2026-12-02 09:20:30 UTC  CROP  X01 X01_c01.jpg scan_box=279,1133,427,1236 size=700x487 on=G03
2026-12-02 09:22:19 UTC  READINGS  places=28 letters=56 seen_sha256=37b5e53f9f549738b96e05531b4bb828e39abeec2ec921bfc44de37d942ca56e
2026-12-02 09:24:42 UTC  CROP  P31 P31_c01.jpg scan_box=302,2066,362,2137 size=592x700
2026-12-02 09:24:42 UTC  CROP  P36 P36_c05.jpg scan_box=1235,144,1660,253 size=700x180 on=G01
2026-12-02 09:27:26 UTC  APPLY  places=28 changed=18 page_sha256=7ff0d502930a44a6e9f55ad028fd0c758cdaf855d70a9e7f2e814abfa29ee981 answers_sha256=6ab93366be47e5c821419fe4fb13987192a40c950066b76c6fdcb1a7b213cc59 unknown_commands=0
2026-12-02 09:27:26 UTC  DONE  all conditions hold
2026-12-02 09:50:19 UTC  DONE  all conditions hold
```
