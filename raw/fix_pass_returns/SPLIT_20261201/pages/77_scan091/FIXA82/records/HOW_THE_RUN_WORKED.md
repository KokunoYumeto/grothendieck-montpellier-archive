# How the run worked: FIXA82_77_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA82_77_091

Page: cote 77, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:24:49 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=10
2026-12-01 15:25:09 UTC  CROP  P01 P01_c01.jpg scan_box=464,182,910,276 size=700x148 on=G01
2026-12-01 15:25:10 UTC  CROP  P01 P01_c02.jpg scan_box=1168,165,1614,286 size=700x190 on=G01
2026-12-01 15:25:10 UTC  CROP  P02 P02_c01.jpg scan_box=268,307,599,406 size=700x209 on=G01
2026-12-01 15:25:10 UTC  CROP  P03 P03_c01.jpg scan_box=1188,282,1660,363 size=700x120 on=G01
2026-12-01 15:25:10 UTC  CROP  P03 P03_c02.jpg scan_box=1180,350,1634,403 size=700x82 on=G01
2026-12-01 15:25:10 UTC  CROP  P03 P03_c03.jpg scan_box=629,384,1178,434 size=700x64 on=G01
2026-12-01 15:25:10 UTC  CROP  P04 P04_c01.jpg scan_box=911,410,1097,485 size=700x282 on=G01
2026-12-01 15:25:10 UTC  CROP  P05 P05_c01.jpg scan_box=515,742,1314,902 size=700x140 on=page.jpg
2026-12-01 15:25:10 UTC  CROP  P05 P05_c02.jpg scan_box=1313,742,1665,910 size=700x334 on=page.jpg
2026-12-01 15:25:10 UTC  CROP  P05 P05_c03.jpg scan_box=483,994,1322,1134 size=700x117 on=page.jpg
2026-12-01 15:25:30 UTC  CROP  P05 P05_c04.jpg scan_box=255,419,679,567 size=700x244 on=page.jpg
2026-12-01 15:25:30 UTC  CROP  P06 P06_c01.jpg scan_box=555,1327,987,1541 size=700x347 on=G02
2026-12-01 15:25:30 UTC  CROP  P06 P06_c02.jpg scan_box=1067,1410,1364,1529 size=700x280 on=G02
2026-12-01 15:25:30 UTC  CROP  P07 P07_c01.jpg scan_box=377,1509,844,1663 size=700x231 on=G02
2026-12-01 15:25:30 UTC  CROP  P07 P07_c02.jpg scan_box=826,1532,1281,1662 size=700x200 on=G02
2026-12-01 15:25:30 UTC  CROP  P08 P08_c01.jpg scan_box=519,1641,946,1793 size=700x249 on=G03
2026-12-01 15:25:30 UTC  CROP  P08 P08_c02.jpg scan_box=1240,1662,1523,1855 size=700x477 on=G03
2026-12-01 15:25:30 UTC  CROP  P08 P08_c03.jpg scan_box=804,1740,932,1857 size=700x640 on=G03
2026-12-01 15:25:30 UTC  CROP  P09 P09_c01.jpg scan_box=468,1931,807,2062 size=700x271 on=G03
2026-12-01 15:25:31 UTC  CROP  P09 P09_c02.jpg scan_box=775,1921,1108,2076 size=700x326 on=G03
2026-12-01 15:25:31 UTC  CROP  P09 P09_c03.jpg scan_box=1117,1887,1485,2058 size=700x325 on=G03
2026-12-01 15:25:31 UTC  CROP  P09 P09_c04.jpg scan_box=1303,1958,1656,2150 size=700x381 on=G03
2026-12-01 15:25:31 UTC  CROP  P13 P13_c01.jpg scan_box=601,2236,837,2339 size=700x306 on=G04
2026-12-01 15:25:31 UTC  CROP  P15 P15_c01.jpg scan_box=15,307,643,487 size=700x201 on=page.jpg
2026-12-01 15:25:31 UTC  CROP  P15 P15_c02.jpg scan_box=0,423,299,687 size=700x618 on=page.jpg
2026-12-01 15:25:31 UTC  CROP  P17 P17_c01.jpg scan_box=0,786,319,1018 size=700x509 on=page.jpg
2026-12-01 15:25:31 UTC  CROP  P17 P17_c02.jpg scan_box=31,966,291,1150 size=700x495 on=page.jpg
2026-12-01 15:25:31 UTC  CROP  P17 P17_c03.jpg scan_box=35,1780,639,1977 size=700x228 on=page.jpg
2026-12-01 15:25:58 UTC  CROP  P15 P15_c03.jpg scan_box=3,243,535,779 size=695x700 on=page.jpg
2026-12-01 15:25:58 UTC  CROP  P17 P17_c04.jpg scan_box=0,770,327,1162 size=584x700 on=page.jpg
2026-12-01 15:25:58 UTC  CROP  P05 P05_c05.jpg scan_box=810,355,1645,611 size=700x215 on=page.jpg
2026-12-01 15:25:58 UTC  CROP  P01 P01_c03.jpg scan_box=1048,234,1653,374 size=700x162 on=G01
2026-12-01 15:25:58 UTC  CROP  P03 P03_c04.jpg scan_box=281,358,758,447 size=700x131 on=G01
2026-12-01 15:25:58 UTC  CROP  P06 P06_c03.jpg scan_box=541,1414,744,1531 size=700x403 on=G02
2026-12-01 15:25:58 UTC  CROP  P13 P13_c02.jpg scan_box=501,2259,750,2348 size=700x250 on=G04
2026-12-01 15:25:58 UTC  CROP  P09 P09_c05.jpg scan_box=618,1942,720,2012 size=700x480 on=G03
2026-12-01 15:27:25 UTC  READINGS  places=12 letters=24 seen_sha256=f841227b37c4141100bffffd210eaf3fa0bffed4604f579ac1e229f6a5cf32c6
2026-12-01 15:31:06 UTC  APPLY  places=12 changed=8 page_sha256=42c3614201f6bf5780d53784b7a3f7018b87ceee62529508e793f59bf9082344 answers_sha256=1795dd09b277da21ed86625ad567b1987e2fe24b7a046130e8c389a9fb262b7e unknown_commands=0
2026-12-01 15:31:06 UTC  DONE  all conditions hold
2026-12-01 15:39:22 UTC  DONE  all conditions hold
```
