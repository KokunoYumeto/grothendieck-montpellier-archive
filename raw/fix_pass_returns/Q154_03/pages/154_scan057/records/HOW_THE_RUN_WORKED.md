# How the run worked: Q154_03_154_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_03_154_057

Page: cote 154, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 08:33:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 6 |
| PLAIN | 7 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 23 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:24:43 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=3
2026-12-03 08:25:52 UTC  CROP  P01 P01_c01.jpg scan_box=139,94,706,146 size=700x64 on=G01
2026-12-03 08:25:52 UTC  CROP  P02 P02_c01.jpg scan_box=1643,28,2058,172 size=700x243 on=G01
2026-12-03 08:25:52 UTC  CROP  P02 P02_c02.jpg scan_box=2045,27,2494,220 size=700x301 on=G01
2026-12-03 08:25:52 UTC  CROP  P03 P03_c01.jpg scan_box=1985,224,2170,300 size=700x288 on=G01
2026-12-03 08:25:52 UTC  CROP  P04 P04_c01.jpg scan_box=2463,5,2723,229 size=700x603 on=page.jpg
2026-12-03 08:25:53 UTC  CROP  P05 P05_c01.jpg scan_box=2406,244,2760,462 size=700x431 on=page.jpg
2026-12-03 08:25:53 UTC  CROP  P06 P06_c01.jpg scan_box=2479,150,2697,286 size=700x437 on=page.jpg
2026-12-03 08:25:53 UTC  CROP  P07 P07_c01.jpg scan_box=1250,301,1603,613 size=700x619 on=page.jpg
2026-12-03 08:25:53 UTC  CROP  P08 P08_c01.jpg scan_box=1742,145,1971,296 size=700x462 on=page.jpg
2026-12-03 08:25:53 UTC  CROP  P09 P09_c01.jpg scan_box=2168,150,2422,301 size=700x416 on=page.jpg
2026-12-03 08:25:53 UTC  CROP  P10 P10_c01.jpg scan_box=1359,150,1572,312 size=700x532 on=page.jpg
2026-12-03 08:25:54 UTC  CROP  P11 P11_c01.jpg scan_box=1997,207,2127,286 size=700x425 on=page.jpg
2026-12-03 08:25:54 UTC  CROP  P12 P12_c01.jpg scan_box=2380,207,2620,301 size=700x274 on=page.jpg
2026-12-03 08:25:54 UTC  CROP  P22 P22_c01.jpg scan_box=2521,820,2635,976 size=512x700 on=page.jpg
2026-12-03 08:25:54 UTC  CROP  P27 P27_c01.jpg scan_box=753,1072,901,1159 size=700x411 on=G04
2026-12-03 08:25:54 UTC  CROP  P28 P28_c01.jpg scan_box=770,1159,892,1224 size=700x373 on=G04
2026-12-03 08:25:54 UTC  CROP  P29 P29_c01.jpg scan_box=1190,1079,1281,1147 size=700x523 on=G04
2026-12-03 08:25:55 UTC  CROP  P30 P30_c01.jpg scan_box=1183,1150,1287,1220 size=700x471 on=G04
2026-12-03 08:25:55 UTC  CROP  P31 P31_c01.jpg scan_box=1582,1397,1722,1553 size=628x700 on=page.jpg
2026-12-03 08:27:02 UTC  CROP  P08 P08_c02.jpg scan_box=741,633,1032,769 size=700x327 on=page.jpg
2026-12-03 08:27:03 UTC  CROP  P09 P09_c02.jpg scan_box=430,643,737,769 size=700x287 on=page.jpg
2026-12-03 08:27:03 UTC  CROP  P12 P12_c02.jpg scan_box=409,758,752,1013 size=700x520 on=page.jpg
2026-12-03 08:27:03 UTC  CROP  P13 P13_c01.jpg scan_box=2412,259,2749,457 size=700x411 on=page.jpg
2026-12-03 08:27:03 UTC  CROP  P14 P14_c01.jpg scan_box=2458,0,2718,234 size=700x630 on=page.jpg
2026-12-03 08:27:03 UTC  CROP  P22 P22_c02.jpg scan_box=2531,244,2625,327 size=700x618 on=page.jpg
2026-12-03 08:27:03 UTC  CROP  P23 P23_c01.jpg scan_box=783,768,1043,982 size=700x576 on=page.jpg
2026-12-03 08:27:04 UTC  CROP  P24 P24_c01.jpg scan_box=793,960,1281,1361 size=700x575 on=page.jpg
2026-12-03 08:27:52 UTC  READINGS  places=31 letters=61 seen_sha256=57b4cc50e45cb00832cce7e97875eef3749a43fa54b5bd942df2b985f4e866c9
2026-12-03 08:29:22 UTC  CROP  P06 P06_c02.jpg scan_box=2510,5,2594,57 size=700x433 on=page.jpg
2026-12-03 08:29:22 UTC  CROP  P08 P08_c03.jpg scan_box=1374,176,1561,306 size=700x487 on=page.jpg
2026-12-03 08:29:22 UTC  CROP  P10 P10_c02.jpg scan_box=2383,237,2454,289 size=700x513 on=G01
2026-12-03 08:29:22 UTC  CROP  P11 P11_c02.jpg scan_box=2445,240,2480,293 size=462x700 on=G01
2026-12-03 08:29:22 UTC  CROP  P12 P12_c03.jpg scan_box=2489,237,2558,295 size=700x588 on=G01
2026-12-03 08:29:23 UTC  CROP  P25 P25_c01.jpg scan_box=684,763,763,961 size=279x700 on=page.jpg
2026-12-03 08:30:53 UTC  CROP  X01 X01_c01.jpg scan_box=2422,233,2651,374 size=700x431 on=page.jpg
2026-12-03 08:30:53 UTC  CROP  X02 X02_c01.jpg scan_box=212,1303,1271,1371 size=700x45 on=page.jpg
2026-12-03 08:33:53 UTC  APPLY  places=31 changed=14 page_sha256=366a75548dd5527304d18f286e3ad9f26d01e7a2443327d61be3046f3702a850 answers_sha256=3789ed47ccf3fd28de9fc8f1cefa64023b55c5152892dbbd7105a9469f38b978 unknown_commands=0
2026-12-03 08:33:54 UTC  DONE  all conditions hold
```
