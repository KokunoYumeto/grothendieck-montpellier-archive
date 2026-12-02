# How the run worked: Q64_09_64_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_09_64_115

Page: cote 64, scan 115. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:30 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=26
2026-12-02 12:44:23 UTC  CROP  P01 P01_c01.jpg scan_box=705,61,956,163 size=700x284
2026-12-02 12:44:23 UTC  CROP  P02 P02_c01.jpg scan_box=552,261,832,341 size=700x200
2026-12-02 12:44:24 UTC  CROP  P02 P02_c02.jpg scan_box=578,353,1028,489 size=700x212
2026-12-02 12:44:24 UTC  CROP  P05 P05_c01.jpg scan_box=897,545,1008,645 size=700x631
2026-12-02 12:44:24 UTC  CROP  P07 P07_c01.jpg scan_box=1370,626,1471,708 size=700x568
2026-12-02 12:44:24 UTC  CROP  P08 P08_c01.jpg scan_box=601,794,898,889 size=700x224
2026-12-02 12:44:24 UTC  CROP  P13 P13_c01.jpg scan_box=533,1349,618,1440 size=654x700
2026-12-02 12:44:25 UTC  CROP  P14 P14_c01.jpg scan_box=816,1325,887,1434 size=456x700
2026-12-02 12:44:25 UTC  CROP  P15 P15_c01.jpg scan_box=931,1313,1002,1423 size=452x700
2026-12-02 12:44:25 UTC  CROP  P16 P16_c01.jpg scan_box=1287,1264,1588,1376 size=700x260
2026-12-02 12:44:25 UTC  CROP  P17 P17_c01.jpg scan_box=224,1449,751,1559 size=700x146
2026-12-02 12:44:25 UTC  CROP  P18 P18_c01.jpg scan_box=222,1585,488,1668 size=700x218
2026-12-02 12:44:26 UTC  CROP  P19 P19_c01.jpg scan_box=588,1661,890,1749 size=700x204 on=G05
2026-12-02 12:44:26 UTC  CROP  P20 P20_c01.jpg scan_box=453,1757,749,1858 size=700x239
2026-12-02 12:44:26 UTC  CROP  P21 P21_c01.jpg scan_box=658,1826,878,1919 size=700x296
2026-12-02 12:44:26 UTC  CROP  P22 P22_c01.jpg scan_box=893,1807,1107,1895 size=700x288
2026-12-02 12:44:26 UTC  CROP  P23 P23_c01.jpg scan_box=498,1949,645,2018 size=700x329
2026-12-02 12:44:27 UTC  CROP  P24 P24_c01.jpg scan_box=646,2089,854,2174 size=700x286
2026-12-02 12:44:27 UTC  CROP  P25 P25_c01.jpg scan_box=592,2165,812,2239 size=700x235
2026-12-02 12:44:27 UTC  CROP  P26 P26_c01.jpg scan_box=614,2236,882,2347 size=700x290
2026-12-02 12:45:49 UTC  CROP  P26 P26_c02.jpg scan_box=1112,2212,1552,2326 size=700x181
2026-12-02 12:45:49 UTC  CROP  P05 P05_c02.jpg scan_box=515,574,849,680 size=700x222
2026-12-02 12:45:49 UTC  CROP  P24 P24_c02.jpg scan_box=503,2047,833,2123 size=700x161
2026-12-02 12:45:49 UTC  CROP  P23 P23_c02.jpg scan_box=677,1902,1117,2009 size=700x170
2026-12-02 12:47:37 UTC  READINGS  places=20 letters=40 seen_sha256=1565857dc8d46a93502fe85e09da8454d6c42bc2b9d3ceabf90d531c404b3a1a
2026-12-02 12:51:40 UTC  APPLY  places=20 changed=15 page_sha256=6731558e43b1bb383110db2ba32cb73138976f46de9e32b06275c84ad39a04c3 answers_sha256=4beeecb7e0fbbd8073de8631d2acf6c4ff263b4e1fd16c564301f88bb281a474 unknown_commands=0
2026-12-02 12:51:41 UTC  DONE  all conditions hold
2026-12-02 13:15:35 UTC  DONE  all conditions hold
```
