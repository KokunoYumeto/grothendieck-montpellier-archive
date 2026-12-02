# How the run worked: Q160_01_160_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_01_160_006

Page: cote 160, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 10 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:40 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=45
2026-12-02 08:42:53 UTC  CROP  P02 P02_c01.jpg scan_box=1366,48,1477,146 size=700x618
2026-12-02 08:42:53 UTC  CROP  P03 P03_c01.jpg scan_box=358,166,465,225 size=700x386
2026-12-02 08:42:53 UTC  CROP  P06 P06_c01.jpg scan_box=477,285,562,332 size=700x387
2026-12-02 08:42:53 UTC  CROP  P08 P08_c01.jpg scan_box=601,369,704,451 size=700x557
2026-12-02 08:42:53 UTC  CROP  P09 P09_c01.jpg scan_box=1404,372,1578,448 size=700x306
2026-12-02 08:42:54 UTC  CROP  P11 P11_c01.jpg scan_box=741,467,925,544 size=700x293
2026-12-02 08:42:54 UTC  CROP  P12 P12_c01.jpg scan_box=1470,458,1624,547 size=700x405
2026-12-02 08:42:54 UTC  CROP  P13 P13_c01.jpg scan_box=510,578,556,640 size=519x700
2026-12-02 08:42:54 UTC  CROP  P14 P14_c01.jpg scan_box=648,557,1104,644 size=700x134
2026-12-02 08:42:54 UTC  CROP  P17 P17_c01.jpg scan_box=649,815,724,871 size=700x523
2026-12-02 08:42:54 UTC  CROP  P19 P19_c01.jpg scan_box=324,984,638,1104 size=700x268
2026-12-02 08:42:55 UTC  CROP  P20 P20_c01.jpg scan_box=1151,966,1282,1054 size=700x470
2026-12-02 08:42:55 UTC  CROP  P22 P22_c01.jpg scan_box=1417,1084,1669,1164 size=700x222
2026-12-02 08:42:55 UTC  CROP  P23 P23_c01.jpg scan_box=973,1203,1118,1256 size=700x256
2026-12-02 08:42:55 UTC  CROP  P24 P24_c01.jpg scan_box=440,1257,551,1366 size=700x687
2026-12-02 08:42:55 UTC  CROP  P27 P27_c01.jpg scan_box=238,1410,893,1593 size=700x196
2026-12-02 08:42:55 UTC  CROP  P27 P27_c02.jpg scan_box=892,1408,1541,1597 size=700x204
2026-12-02 08:42:56 UTC  CROP  P28 P28_c01.jpg scan_box=320,1630,544,1723 size=700x291
2026-12-02 08:42:56 UTC  CROP  P29 P29_c01.jpg scan_box=736,1620,869,1712 size=700x484
2026-12-02 08:42:56 UTC  CROP  P30 P30_c01.jpg scan_box=986,1606,1296,1706 size=700x226
2026-12-02 08:42:56 UTC  CROP  P32 P32_c01.jpg scan_box=1257,1706,1442,1852 size=700x552
2026-12-02 08:42:56 UTC  CROP  P33 P33_c01.jpg scan_box=410,1813,541,1881 size=700x363
2026-12-02 08:42:57 UTC  CROP  P34 P34_c01.jpg scan_box=833,1809,1160,1874 size=700x139
2026-12-02 08:42:57 UTC  CROP  P35 P35_c01.jpg scan_box=1321,1807,1412,1880 size=700x562
2026-12-02 08:42:57 UTC  CROP  P36 P36_c01.jpg scan_box=446,1857,639,1980 size=700x446
2026-12-02 08:42:57 UTC  CROP  P37 P37_c01.jpg scan_box=684,1861,1206,1985 size=700x166
2026-12-02 08:42:57 UTC  CROP  P38 P38_c01.jpg scan_box=1235,1878,1295,1995 size=359x700
2026-12-02 08:42:57 UTC  CROP  P39 P39_c01.jpg scan_box=1405,1890,1638,1986 size=700x288
2026-12-02 08:42:57 UTC  CROP  P40 P40_c01.jpg scan_box=430,1985,731,2077 size=700x214
2026-12-02 08:42:58 UTC  CROP  P41 P41_c01.jpg scan_box=1335,2058,1567,2145 size=700x262
2026-12-02 08:42:58 UTC  CROP  P42 P42_c01.jpg scan_box=1005,2172,1251,2266 size=700x267
2026-12-02 08:42:58 UTC  CROP  P43 P43_c01.jpg scan_box=1293,2156,1536,2242 size=700x248
2026-12-02 08:42:58 UTC  CROP  P44 P44_c01.jpg scan_box=627,2235,875,2328 size=700x262
2026-12-02 08:42:58 UTC  CROP  P45 P45_c01.jpg scan_box=926,2311,1106,2356 size=700x175
2026-12-02 08:42:58 UTC  CROP  P46 P46_c01.jpg scan_box=24,1834,480,2343 size=627x700 on=page.jpg
2026-12-02 08:45:13 UTC  CROP  P19 P19_c02.jpg scan_box=1407,873,1615,969 size=700x323
2026-12-02 08:45:13 UTC  CROP  P22 P22_c02.jpg scan_box=1539,1086,1667,1159 size=700x399
2026-12-02 08:45:13 UTC  CROP  P27 P27_c03.jpg scan_box=896,1412,1040,1506 size=700x457
2026-12-02 08:45:14 UTC  CROP  P32 P32_c02.jpg scan_box=1298,1719,1371,1871 size=336x700
2026-12-02 08:47:36 UTC  READINGS  places=35 letters=68 seen_sha256=ccaa084a46e19e59154b092a816087880f35b93bffa1122914cf198681f159bb
2026-12-02 08:50:36 UTC  CROP  P21 P21_c01.jpg scan_box=946,1093,1046,1162 size=700x483 on=G03
2026-12-02 08:50:36 UTC  CROP  X01 X01_c01.jpg scan_box=469,165,607,244 size=700x401 on=G01
2026-12-02 08:53:38 UTC  APPLY  places=35 changed=16 page_sha256=7d2ce96257d14a8696706b30fcb23aaa9c5aa64750cf16ed17ba29612c7d9b7b answers_sha256=039df37b33a6b5a44e167ce6700e2f2318f23863932a5f323157ef93dd70d35f unknown_commands=0
2026-12-02 08:53:39 UTC  DONE  all conditions hold
2026-12-02 09:01:32 UTC  DONE  all conditions hold
```
