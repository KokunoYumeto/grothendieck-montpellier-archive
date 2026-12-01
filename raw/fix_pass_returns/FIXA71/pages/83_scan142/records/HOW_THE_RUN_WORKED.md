# How the run worked: FIXA71_83_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_142

Page: cote 83, scan 142. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 19 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:49:06 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=0
2026-12-01 10:49:23 UTC  CROP  P01 P01_c01.jpg scan_box=550,67,1053,176 size=700x152 on=page.jpg
2026-12-01 10:49:23 UTC  CROP  P02 P02_c01.jpg scan_box=480,199,764,275 size=700x187
2026-12-01 10:49:23 UTC  CROP  P03 P03_c01.jpg scan_box=1241,217,1307,292 size=616x700
2026-12-01 10:49:24 UTC  CROP  P04 P04_c01.jpg scan_box=420,286,680,381 size=700x256
2026-12-01 10:49:24 UTC  CROP  P04 P04_c02.jpg scan_box=760,271,948,382 size=700x413
2026-12-01 10:49:24 UTC  CROP  P04 P04_c03.jpg scan_box=1333,268,1546,393 size=700x411
2026-12-01 10:49:24 UTC  CROP  P05 P05_c01.jpg scan_box=257,551,364,643 size=700x602
2026-12-01 10:49:25 UTC  CROP  P06 P06_c01.jpg scan_box=252,639,484,715 size=700x229
2026-12-01 10:49:25 UTC  CROP  P07 P07_c01.jpg scan_box=609,643,777,750 size=700x446
2026-12-01 10:49:25 UTC  CROP  P08 P08_c01.jpg scan_box=551,765,998,855 size=700x141
2026-12-01 10:49:25 UTC  CROP  P09 P09_c01.jpg scan_box=402,857,607,956 size=700x338 on=G03
2026-12-01 10:49:26 UTC  CROP  P10 P10_c01.jpg scan_box=1330,871,1407,956 size=634x700
2026-12-01 10:49:26 UTC  CROP  P11 P11_c01.jpg scan_box=625,1081,924,1170 size=700x208
2026-12-01 10:49:27 UTC  CROP  P12 P12_c01.jpg scan_box=287,1203,360,1284 size=631x700
2026-12-01 10:49:27 UTC  CROP  P13 P13_c01.jpg scan_box=854,1317,1036,1401 size=700x323
2026-12-01 10:49:27 UTC  CROP  P14 P14_c01.jpg scan_box=1350,1322,1613,1417 size=700x253
2026-12-01 10:49:27 UTC  CROP  P15 P15_c01.jpg scan_box=298,1543,471,1660 size=700x473 on=G04
2026-12-01 10:49:39 UTC  CROP  P15 P15_c02.jpg scan_box=534,1535,875,1634 size=700x203 on=G04
2026-12-01 10:49:39 UTC  CROP  P16 P16_c01.jpg scan_box=653,1732,741,1810 size=700x620
2026-12-01 10:49:39 UTC  CROP  P17 P17_c01.jpg scan_box=740,1791,987,1925 size=700x380
2026-12-01 10:49:40 UTC  CROP  P17 P17_c02.jpg scan_box=752,1802,985,1929 size=700x382 on=G05
2026-12-01 10:49:40 UTC  CROP  P18 P18_c01.jpg scan_box=601,1965,836,2058 size=700x277
2026-12-01 10:49:40 UTC  CROP  P19 P19_c01.jpg scan_box=831,1962,1045,2050 size=700x288
2026-12-01 10:49:41 UTC  CROP  P20 P20_c01.jpg scan_box=610,2073,725,2148 size=700x457
2026-12-01 10:49:41 UTC  CROP  P21 P21_c01.jpg scan_box=692,2123,879,2228 size=700x393
2026-12-01 10:49:42 UTC  CROP  P21 P21_c02.jpg scan_box=976,2126,1158,2225 size=700x381
2026-12-01 10:49:42 UTC  CROP  P22 P22_c01.jpg scan_box=423,2206,672,2287 size=700x228
2026-12-01 10:49:42 UTC  CROP  P23 P23_c01.jpg scan_box=307,2246,1049,2338 size=700x87 on=page.jpg
2026-12-01 10:49:43 UTC  CROP  P24 P24_c01.jpg scan_box=965,2242,1240,2314 size=700x183 on=page.jpg
2026-12-01 10:49:43 UTC  CROP  P25 P25_c01.jpg scan_box=1204,2242,1567,2318 size=700x147 on=page.jpg
2026-12-01 10:49:43 UTC  CROP  P26 P26_c01.jpg scan_box=677,2298,1065,2350 size=700x94 on=page.jpg
2026-12-01 10:49:44 UTC  CROP  P27 P27_c01.jpg scan_box=897,2294,1204,2350 size=700x128 on=page.jpg
2026-12-01 10:49:44 UTC  CROP  P28 P28_c01.jpg scan_box=1104,2290,1412,2350 size=700x136 on=page.jpg
2026-12-01 10:49:44 UTC  CROP  P29 P29_c01.jpg scan_box=71,2266,203,2350 size=700x445 on=page.jpg
2026-12-01 10:50:00 UTC  CROP  P17 P17_c03.jpg scan_box=63,1687,945,1831 size=700x114 on=page.jpg
2026-12-01 10:50:01 UTC  CROP  P23 P23_c02.jpg scan_box=472,2257,633,2313 size=700x243
2026-12-01 10:50:02 UTC  CROP  P25 P25_c02.jpg scan_box=1354,2246,1545,2308 size=700x227
2026-12-01 10:50:03 UTC  CROP  P26 P26_c02.jpg scan_box=985,2286,1129,2350 size=700x311 on=page.jpg
2026-12-01 10:50:03 UTC  CROP  P29 P29_c02.jpg scan_box=7,2274,120,2350 size=700x471 on=page.jpg
2026-12-01 10:50:37 UTC  READINGS  places=29 letters=44 seen_sha256=942911181ba5f4d2acc62ad13fc69d071e1805cf0bb933139e7c9e8fe6f0c2d7
2026-12-01 10:51:00 UTC  CROP  P09 P09_c02.jpg scan_box=613,882,1139,993 size=700x148 on=G03
2026-12-01 10:51:01 UTC  CROP  P11 P11_c02.jpg scan_box=1021,1069,1249,1173 size=700x319
2026-12-01 10:51:02 UTC  CROP  P14 P14_c02.jpg scan_box=1078,1317,1609,1427 size=700x145
2026-12-01 10:51:03 UTC  CROP  P17 P17_c04.jpg scan_box=870,1860,1008,1927 size=700x340 on=G05
2026-12-01 10:51:06 UTC  CROP  P27 P27_c02.jpg scan_box=1056,2278,1248,2350 size=700x262 on=page.jpg
2026-12-01 10:52:23 UTC  APPLY  places=29 changed=12 page_sha256=bee6ea1a1873b4740ecdb7bf2fb9030290b1290a01d9d388971c2b93a70eaa9d answers_sha256=822af3478eb9990a1951615da21dea666eecb9c96d5602fd62938fee3eb3459a unknown_commands=0
2026-12-01 10:52:37 UTC  DONE  all conditions hold
2026-12-01 15:31:35 UTC  DONE  all conditions hold
```
