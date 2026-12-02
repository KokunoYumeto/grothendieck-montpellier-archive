# How the run worked: Q134x2_12_134-2_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_12_134-2_044

Page: cote 134-2, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 15 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 30 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 2 |
| kept, on a close-up | 15 |

Changed without a close-up: P16 (none (G05 x1.00)), P38 (none (G09 x1.00)).

## The log

```
2026-12-02 08:39:31 UTC  PLACES  places=32 pictures=9 his=10 placed_by_map=40
2026-12-02 08:40:18 UTC  CROP  P01 P01_c01.jpg scan_box=1019,96,1140,150 size=700x312
2026-12-02 08:40:19 UTC  CROP  P02 P02_c01.jpg scan_box=1586,123,1678,220 size=664x700 on=page.jpg
2026-12-02 08:40:19 UTC  CROP  P03 P03_c01.jpg scan_box=1265,256,1406,314 size=700x288
2026-12-02 08:40:19 UTC  CROP  P04 P04_c01.jpg scan_box=1543,419,1661,469 size=700x297
2026-12-02 08:40:19 UTC  CROP  P05 P05_c01.jpg scan_box=1422,468,1661,526 size=700x170
2026-12-02 08:40:19 UTC  CROP  P06 P06_c01.jpg scan_box=176,563,457,638 size=700x187
2026-12-02 08:40:19 UTC  CROP  P07 P07_c01.jpg scan_box=763,578,873,628 size=700x318
2026-12-02 08:40:20 UTC  CROP  P08 P08_c01.jpg scan_box=1313,627,1475,687 size=700x259
2026-12-02 08:40:20 UTC  CROP  P09 P09_c01.jpg scan_box=268,779,389,834 size=700x318
2026-12-02 08:40:20 UTC  CROP  P10 P10_c01.jpg scan_box=1463,795,1535,848 size=700x515
2026-12-02 08:40:20 UTC  CROP  P12 P12_c01.jpg scan_box=784,861,928,939 size=700x379
2026-12-02 08:40:20 UTC  CROP  P13 P13_c01.jpg scan_box=1353,898,1455,946 size=700x329
2026-12-02 08:40:21 UTC  CROP  P14 P14_c01.jpg scan_box=577,944,744,1001 size=700x239
2026-12-02 08:40:21 UTC  CROP  P15 P15_c01.jpg scan_box=1184,951,1487,1018 size=700x155
2026-12-02 08:40:21 UTC  CROP  P17 P17_c01.jpg scan_box=401,1101,661,1166 size=700x175
2026-12-02 08:40:21 UTC  CROP  P18 P18_c01.jpg scan_box=256,1145,647,1211 size=700x118
2026-12-02 08:40:21 UTC  CROP  P19 P19_c01.jpg scan_box=912,1163,957,1207 size=700x684
2026-12-02 08:40:22 UTC  CROP  P20 P20_c01.jpg scan_box=422,1210,555,1272 size=700x326
2026-12-02 08:40:22 UTC  CROP  P21 P21_c01.jpg scan_box=662,1215,718,1267 size=700x650
2026-12-02 08:40:22 UTC  CROP  P22 P22_c01.jpg scan_box=173,1267,342,1318 size=700x211
2026-12-02 08:40:22 UTC  CROP  P23 P23_c01.jpg scan_box=489,1416,649,1484 size=700x298
2026-12-02 08:40:22 UTC  CROP  P25 P25_c01.jpg scan_box=923,1523,1195,1583 size=700x154
2026-12-02 08:40:23 UTC  CROP  P32 P32_c01.jpg scan_box=167,1956,304,2017 size=700x312
2026-12-02 08:40:23 UTC  CROP  P33 P33_c01.jpg scan_box=1180,1961,1260,2012 size=700x446
2026-12-02 08:40:23 UTC  CROP  P35 P35_c01.jpg scan_box=531,2006,924,2080 size=700x132
2026-12-02 08:40:23 UTC  CROP  P36 P36_c01.jpg scan_box=788,2060,840,2120 size=607x700
2026-12-02 08:40:23 UTC  CROP  P39 P39_c01.jpg scan_box=1072,2118,1276,2182 size=700x220
2026-12-02 08:40:23 UTC  CROP  P40 P40_c01.jpg scan_box=455,2170,774,2229 size=700x129
2026-12-02 08:41:58 UTC  READINGS  places=32 letters=63 seen_sha256=828612e27b71372c5db9863e6d661e1e290ce985c9c8483557db5ac3b13c4580
2026-12-02 08:43:52 UTC  CROP  P05 P05_c02.jpg scan_box=1582,399,1682,527 size=547x700 on=page.jpg
2026-12-02 08:43:52 UTC  CROP  P37 P37_c01.jpg scan_box=813,2064,876,2122 size=700x644
2026-12-02 08:43:53 UTC  CROP  X01 X01_c01.jpg scan_box=1550,1864,1678,1964 size=700x547 on=page.jpg
2026-12-02 08:43:53 UTC  CROP  X02 X02_c01.jpg scan_box=1436,836,1507,894 size=700x572 on=G04
2026-12-02 08:43:53 UTC  CROP  X03 X03_c01.jpg scan_box=1416,2021,1501,2071 size=700x412 on=G09
2026-12-02 08:43:53 UTC  CROP  P15 P15_c02.jpg scan_box=1387,949,1477,1010 size=700x474
2026-12-02 08:46:14 UTC  APPLY  places=32 changed=15 page_sha256=4192c2fdba28e96fef0b6c9b318b63b4386e554e06d421fe0a47c4c02f127ec6 answers_sha256=346cc599c5071f20e380e81cf62a8d96de5b83e1bd0c585955682c2c5ae09151 unknown_commands=0
2026-12-02 08:46:14 UTC  DONE  all conditions hold
2026-12-02 08:48:50 UTC  CROP  P34 P34_c01.jpg scan_box=1480,1961,1631,2018 size=700x264
2026-12-02 08:50:31 UTC  APPLY  places=32 changed=20 page_sha256=31c18696af677504fa9abbbff708910e93569f6af588b3aa3c533aedb91f3482 answers_sha256=1702eab34da20e383299ccbffbb67497ed0f06c35be2d6bb6757d535641aa50e unknown_commands=0
2026-12-02 08:50:31 UTC  DONE  all conditions hold
2026-12-02 08:53:17 UTC  DONE  all conditions hold
```
