# How the run worked: Q98_02_98_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_02_98_018

Page: cote 98, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:25:25 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-02 09:27:17 UTC  CROP  P01 P01_c01.jpg scan_box=50,132,405,269 size=700x270
2026-12-02 09:27:17 UTC  CROP  P01 P01_c02.jpg scan_box=523,123,1030,243 size=700x166
2026-12-02 09:27:18 UTC  CROP  P03 P03_c01.jpg scan_box=728,275,1197,390 size=700x172
2026-12-02 09:27:19 UTC  CROP  P07 P07_c01.jpg scan_box=807,540,1238,664 size=700x201
2026-12-02 09:27:19 UTC  CROP  P08 P08_c01.jpg scan_box=307,795,761,886 size=700x140
2026-12-02 09:27:20 UTC  CROP  P09 P09_c01.jpg scan_box=1448,744,1615,848 size=700x436
2026-12-02 09:27:21 UTC  CROP  P10 P10_c01.jpg scan_box=802,972,1449,1080 size=700x117
2026-12-02 09:27:21 UTC  CROP  P11 P11_c01.jpg scan_box=231,1112,743,1220 size=700x148
2026-12-02 09:27:22 UTC  CROP  P12 P12_c01.jpg scan_box=887,1314,1044,1421 size=700x477
2026-12-02 09:27:22 UTC  CROP  P13 P13_c01.jpg scan_box=1328,1287,1678,1401 size=700x228
2026-12-02 09:27:23 UTC  CROP  P14 P14_c01.jpg scan_box=778,1421,1323,1523 size=700x131
2026-12-02 09:27:24 UTC  CROP  P17 P17_c01.jpg scan_box=1149,1630,1329,1734 size=700x404
2026-12-02 09:27:24 UTC  CROP  P19 P19_c01.jpg scan_box=384,1758,507,1849 size=700x518
2026-12-02 09:27:25 UTC  CROP  P21 P21_c01.jpg scan_box=391,1850,517,1932 size=700x456
2026-12-02 09:27:26 UTC  CROP  P22 P22_c01.jpg scan_box=862,1941,1285,2050 size=700x180
2026-12-02 09:27:27 UTC  CROP  P22 P22_c02.jpg scan_box=1363,1921,1574,2016 size=700x315
2026-12-02 09:27:27 UTC  CROP  P23 P23_c01.jpg scan_box=15,252,271,573 size=558x700 on=page.jpg
2026-12-02 09:27:28 UTC  CROP  P23 P23_c02.jpg scan_box=15,469,279,813 size=537x700 on=page.jpg
2026-12-02 09:29:28 UTC  READINGS  places=15 letters=30 seen_sha256=a0082275f71e3f0e59e8b6b970ab19adbdf7d9c1aa84b45895c3a600a7dac11a
2026-12-02 09:32:04 UTC  CROP  X01 X01_c01.jpg scan_box=640,273,909,383 size=700x286 on=G01
2026-12-02 09:34:35 UTC  APPLY  places=15 changed=11 page_sha256=6db6ccb5345814d419b0e6cc5da6072674a752e9a14891eb2df909e2df8c5484 answers_sha256=651c220b688e139b0fae054de459567d3581c2ba0a71c042f4ea8e1962d61d69 unknown_commands=0
2026-12-02 09:34:35 UTC  DONE  all conditions hold
2026-12-02 09:39:34 UTC  DONE  all conditions hold
```
