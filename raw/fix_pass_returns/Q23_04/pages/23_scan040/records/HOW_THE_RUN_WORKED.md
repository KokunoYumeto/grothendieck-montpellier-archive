# How the run worked: Q23_04_23_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_04_23_040

Page: cote 23, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 15 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:57 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=32
2026-12-02 09:32:35 UTC  CROP  P02 P02_c01.jpg scan_box=689,195,757,287 size=517x700
2026-12-02 09:32:35 UTC  CROP  P03 P03_c01.jpg scan_box=747,184,959,287 size=700x340
2026-12-02 09:32:35 UTC  CROP  P04 P04_c01.jpg scan_box=346,292,481,374 size=700x425
2026-12-02 09:32:35 UTC  CROP  P05 P05_c01.jpg scan_box=1401,324,1534,381 size=700x300
2026-12-02 09:32:35 UTC  CROP  P08 P08_c01.jpg scan_box=616,348,1204,466 size=700x140
2026-12-02 09:32:36 UTC  CROP  P08 P08_c02.jpg scan_box=1203,355,1713,457 size=700x140
2026-12-02 09:32:36 UTC  CROP  P10 P10_c01.jpg scan_box=1166,423,1484,478 size=700x121 on=G01
2026-12-02 09:32:36 UTC  CROP  P11 P11_c01.jpg scan_box=378,619,471,706 size=700x655
2026-12-02 09:32:36 UTC  CROP  X01 X01_c01.jpg scan_box=1271,625,1455,705 size=700x304 on=G02
2026-12-02 09:32:36 UTC  CROP  P13 P13_c01.jpg scan_box=1602,625,1706,746 size=602x700
2026-12-02 09:32:37 UTC  CROP  P14 P14_c01.jpg scan_box=868,833,1311,911 size=700x123
2026-12-02 09:32:37 UTC  CROP  P15 P15_c01.jpg scan_box=1549,827,1719,913 size=700x354
2026-12-02 09:32:37 UTC  CROP  P16 P16_c01.jpg scan_box=739,873,1406,964 size=700x96
2026-12-02 09:32:37 UTC  CROP  P17 P17_c01.jpg scan_box=780,974,896,1077 size=700x622 on=G03
2026-12-02 09:32:37 UTC  CROP  P18 P18_c01.jpg scan_box=1126,955,1642,1084 size=700x175
2026-12-02 09:32:37 UTC  CROP  P19 P19_c01.jpg scan_box=1193,1088,1429,1159 size=700x211
2026-12-02 09:32:38 UTC  CROP  P20 P20_c01.jpg scan_box=622,1189,955,1287 size=700x206
2026-12-02 09:32:38 UTC  CROP  P22 P22_c01.jpg scan_box=645,1315,903,1387 size=700x195
2026-12-02 09:32:38 UTC  CROP  P23 P23_c01.jpg scan_box=884,1409,1092,1531 size=700x411
2026-12-02 09:32:38 UTC  CROP  P25 P25_c01.jpg scan_box=1244,1537,1493,1630 size=700x261
2026-12-02 09:32:38 UTC  CROP  P26 P26_c01.jpg scan_box=1303,1099,1722,1293 size=700x324 on=page.jpg
2026-12-02 09:32:38 UTC  CROP  P27 P27_c01.jpg scan_box=1428,1618,1549,1739 size=700x700
2026-12-02 09:32:39 UTC  CROP  P28 P28_c01.jpg scan_box=623,1822,1036,1979 size=700x266
2026-12-02 09:32:39 UTC  CROP  P28 P28_c02.jpg scan_box=1016,1821,1506,1904 size=700x119
2026-12-02 09:32:39 UTC  CROP  P29 P29_c01.jpg scan_box=1151,1876,1351,1974 size=700x343
2026-12-02 09:32:39 UTC  CROP  P30 P30_c01.jpg scan_box=663,1966,1511,2069 size=700x85
2026-12-02 09:32:39 UTC  CROP  P31 P31_c01.jpg scan_box=865,2075,1352,2157 size=700x118
2026-12-02 09:32:39 UTC  CROP  P31 P31_c02.jpg scan_box=1085,2033,1700,2118 size=700x97
2026-12-02 09:32:39 UTC  CROP  P32 P32_c01.jpg scan_box=1296,2147,1444,2215 size=700x322
2026-12-02 09:33:50 UTC  CROP  P26 P26_c02.jpg scan_box=1422,1520,1712,1629 size=700x263 on=G04
2026-12-02 09:33:50 UTC  CROP  P31 P31_c03.jpg scan_box=1583,2055,1707,2117 size=700x350 on=G05
2026-12-02 09:34:15 UTC  CROP  P26 P26_c03.jpg scan_box=1611,1494,1734,1629 size=638x700 on=page.jpg
2026-12-02 09:35:13 UTC  READINGS  places=29 letters=57 seen_sha256=a208c74ea9c9fcc403d0c047b2c6042b4759f88fdaf6cde8d5dae8e9f8d3903b
2026-12-02 09:36:44 UTC  CROP  X02 X02_c01.jpg scan_box=643,831,1216,905 size=700x90 on=G02
2026-12-02 09:39:46 UTC  APPLY  places=29 changed=11 page_sha256=3b61d82eb22aa87c23467512a489fb1afc892dbff37a31efa0dd747c3e73c77c answers_sha256=fd678a9b5101a047b72c0a42c0a923f65e96aecde51bd562f5952b56f514886f unknown_commands=0
2026-12-02 09:39:46 UTC  DONE  all conditions hold
2026-12-02 09:43:54 UTC  DONE  all conditions hold
2026-12-02 09:47:14 UTC  DONE  all conditions hold
```
