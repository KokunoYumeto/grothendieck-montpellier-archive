# How the run worked: Q107_01_107_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_01_107_015

Page: cote 107, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:29:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:47 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=7
2026-12-02 11:58:41 UTC  CROP  P01 P01_c01.jpg scan_box=676,155,913,281 size=700x372
2026-12-02 11:58:41 UTC  CROP  P02 P02_c01.jpg scan_box=1596,294,2013,454 size=700x269
2026-12-02 11:58:41 UTC  CROP  P03 P03_c01.jpg scan_box=733,614,913,744 size=700x506
2026-12-02 11:58:41 UTC  CROP  P04 P04_c01.jpg scan_box=1840,547,1915,620 size=700x681 on=G01
2026-12-02 11:58:41 UTC  CROP  P05 P05_c01.jpg scan_box=1961,565,2035,649 size=617x700 on=G01
2026-12-02 11:58:42 UTC  CROP  P06 P06_c01.jpg scan_box=1866,677,1939,747 size=700x671 on=G01
2026-12-02 11:58:42 UTC  CROP  P07 P07_c01.jpg scan_box=541,710,875,954 size=700x511
2026-12-02 11:58:42 UTC  CROP  P08 P08_c01.jpg scan_box=1468,726,1839,903 size=700x334
2026-12-02 11:58:42 UTC  CROP  P09 P09_c01.jpg scan_box=1199,936,1471,1060 size=700x319
2026-12-02 11:58:42 UTC  CROP  P10 P10_c01.jpg scan_box=1449,1036,1608,1206 size=655x700
2026-12-02 11:58:43 UTC  CROP  P11 P11_c01.jpg scan_box=1568,1364,1840,1497 size=700x342 on=G02
2026-12-02 11:58:43 UTC  CROP  P11 P11_c02.jpg scan_box=1880,1382,2224,1503 size=700x246 on=G02
2026-12-02 11:58:43 UTC  CROP  P12 P12_c01.jpg scan_box=254,2367,324,2437 size=700x700 on=G03
2026-12-02 11:58:43 UTC  CROP  P13 P13_c01.jpg scan_box=257,1823,324,2083 size=180x700 on=G03
2026-12-02 11:58:43 UTC  CROP  P14 P14_c01.jpg scan_box=299,2143,374,2392 size=211x700 on=G03
2026-12-02 11:58:43 UTC  CROP  P15 P15_c01.jpg scan_box=394,1918,459,2564 size=70x700 on=G03
2026-12-02 11:58:44 UTC  CROP  P16 P16_c01.jpg scan_box=1275,544,1690,702 size=700x267 on=G01
2026-12-02 12:01:21 UTC  READINGS  places=16 letters=31 seen_sha256=424978236e836836c5246f2aa5ea509935b7fedff93e92ca8c40f79296d6d4c4
2026-12-02 12:03:26 UTC  CROP  X01 X01_c01.jpg scan_box=494,2306,556,2526 size=197x700 on=G03
2026-12-02 12:03:27 UTC  CROP  X02 X02_c01.jpg scan_box=1094,1612,1147,1857 size=151x700 on=G03
2026-12-02 12:03:27 UTC  CROP  P15 P15_c02.jpg scan_box=330,2174,376,2371 size=163x700 on=G03
2026-12-02 12:03:27 UTC  CROP  P11 P11_c03.jpg scan_box=1324,1368,1583,1503 size=700x365 on=G02
2026-12-02 12:04:35 UTC  CROP  X02 X02_c02.jpg scan_box=1094,1496,1144,1709 size=164x700 on=G03
2026-12-02 12:06:18 UTC  APPLY  places=16 changed=7 page_sha256=791809c3b9de4cd873971b8f1a16840fe410d7cffe28c3f942e833eb7ab5adc6 answers_sha256=77dab4805a84ffd68a2852107a4f986727d65fdbb051d99bd03d2646e7c3d9dc unknown_commands=0
2026-12-02 12:06:18 UTC  DONE  all conditions hold
2026-12-02 12:29:49 UTC  DONE  all conditions hold
```
