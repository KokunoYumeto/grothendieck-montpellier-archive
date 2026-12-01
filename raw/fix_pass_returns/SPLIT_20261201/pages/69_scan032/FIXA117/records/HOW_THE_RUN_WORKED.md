# How the run worked: FIXA117_69_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_032

Page: cote 69, scan 32. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:36:18 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=22
2026-12-01 15:36:58 UTC  CROP  P01 P01_c01.jpg scan_box=1226,194,1345,277 size=700x488
2026-12-01 15:36:58 UTC  CROP  P02 P02_c01.jpg scan_box=696,443,881,514 size=700x269
2026-12-01 15:36:58 UTC  CROP  P03 P03_c01.jpg scan_box=976,442,1130,522 size=700x364
2026-12-01 15:36:58 UTC  CROP  P04 P04_c01.jpg scan_box=407,617,529,683 size=700x379
2026-12-01 15:36:58 UTC  CROP  P05 P05_c01.jpg scan_box=1008,671,1184,779 size=700x430
2026-12-01 15:36:58 UTC  CROP  P09 P09_c01.jpg scan_box=722,1061,926,1137 size=700x261
2026-12-01 15:36:58 UTC  CROP  P10 P10_c01.jpg scan_box=921,1064,1147,1149 size=700x263
2026-12-01 15:36:58 UTC  CROP  P11 P11_c01.jpg scan_box=1016,1054,1181,1115 size=700x259
2026-12-01 15:36:58 UTC  CROP  P12 P12_c01.jpg scan_box=430,1127,772,1195 size=700x139
2026-12-01 15:36:58 UTC  CROP  P13 P13_c01.jpg scan_box=1182,1118,1343,1198 size=700x348
2026-12-01 15:36:58 UTC  CROP  P14 P14_c01.jpg scan_box=774,1197,945,1263 size=700x270
2026-12-01 15:36:58 UTC  CROP  P16 P16_c01.jpg scan_box=624,1364,748,1445 size=700x457
2026-12-01 15:36:58 UTC  CROP  P17 P17_c01.jpg scan_box=475,1450,626,1533 size=700x385
2026-12-01 15:36:58 UTC  CROP  P19 P19_c01.jpg scan_box=1173,1430,1386,1523 size=700x306
2026-12-01 15:36:58 UTC  CROP  P20 P20_c01.jpg scan_box=901,1515,1010,1596 size=700x520
2026-12-01 15:36:58 UTC  CROP  P22 P22_c01.jpg scan_box=558,1770,781,1851 size=700x254
2026-12-01 15:36:58 UTC  CROP  P23 P23_c01.jpg scan_box=841,1844,997,1930 size=700x386
2026-12-01 15:36:58 UTC  CROP  P25 P25_c01.jpg scan_box=541,2019,744,2097 size=700x269
2026-12-01 15:36:58 UTC  CROP  P26 P26_c01.jpg scan_box=747,1996,1124,2070 size=700x137
2026-12-01 15:36:58 UTC  CROP  P27 P27_c01.jpg scan_box=1065,2020,1146,2109 size=637x700
2026-12-01 15:36:58 UTC  CROP  P28 P28_c01.jpg scan_box=275,2069,548,2165 size=700x246
2026-12-01 15:36:58 UTC  CROP  P29 P29_c01.jpg scan_box=493,2104,778,2207 size=700x253
2026-12-01 15:36:58 UTC  CROP  P29 P29_c02.jpg scan_box=740,2104,1235,2203 size=700x140
2026-12-01 15:36:58 UTC  CROP  P31 P31_c01.jpg scan_box=0,357,309,756 size=542x700 on=page.jpg
2026-12-01 15:36:58 UTC  CROP  P31 P31_c02.jpg scan_box=7,1187,306,1549 size=578x700 on=page.jpg
2026-12-01 15:36:59 UTC  CROP  P32 P32_c01.jpg scan_box=0,1999,247,2128 size=700x366 on=page.jpg
2026-12-01 15:37:52 UTC  CROP  P02 P02_c02.jpg scan_box=732,450,785,506 size=662x700 on=G02
2026-12-01 15:37:52 UTC  CROP  P28 P28_c02.jpg scan_box=331,2081,517,2130 size=700x184 on=G05
2026-12-01 15:37:52 UTC  CROP  P29 P29_c03.jpg scan_box=552,2150,889,2203 size=700x110 on=G05
2026-12-01 15:37:52 UTC  CROP  P32 P32_c02.jpg scan_box=7,2012,218,2106 size=700x312 on=G05
2026-12-01 15:37:52 UTC  CROP  P13 P13_c02.jpg scan_box=1200,1123,1325,1188 size=700x364 on=G03
2026-12-01 15:38:23 UTC  READINGS  places=24 letters=35 seen_sha256=55b3e9d22118a6f7fc8ea4cf61a52f0834e9f1b6f6bf724042710ba828ee6b35
2026-12-01 15:39:11 UTC  CROP  P12 P12_c02.jpg scan_box=1047,1094,1204,1142 size=700x214 on=G03
2026-12-01 15:39:11 UTC  CROP  P31 P31_c03.jpg scan_box=25,1316,306,1538 size=700x553 on=page.jpg
2026-12-01 15:39:11 UTC  CROP  P02 P02_c03.jpg scan_box=743,448,846,508 size=700x408 on=G02
2026-12-01 15:39:11 UTC  CROP  P32 P32_c03.jpg scan_box=3,2013,103,2132 size=588x700 on=page.jpg
2026-12-01 15:39:11 UTC  CROP  P05 P05_c02.jpg scan_box=1024,676,1168,731 size=700x267 on=G02
2026-12-01 15:39:50 UTC  CROP  P31 P31_c04.jpg scan_box=0,1191,195,1383 size=700x689 on=page.jpg
2026-12-01 15:39:51 UTC  CROP  P31 P31_c05.jpg scan_box=0,1287,217,1446 size=700x513 on=page.jpg
2026-12-01 15:39:51 UTC  CROP  P29 P29_c04.jpg scan_box=491,2142,891,2205 size=700x110 on=G05
2026-12-01 15:39:51 UTC  CROP  P28 P28_c03.jpg scan_box=316,2065,551,2161 size=700x286 on=G05
2026-12-01 15:40:52 UTC  APPLY  places=24 changed=7 page_sha256=8143e3ed4f290bb7a60b68a0e950f99fdc52e017f8f2ab3ae533666cd1aecef3 answers_sha256=b850bfb71d070f729af67c246c1321dd6ade1118e90a336d2de8222006fd2e1c unknown_commands=0
2026-12-01 15:41:21 UTC  DONE  all conditions hold
2026-12-01 15:44:46 UTC  DONE  all conditions hold
```
