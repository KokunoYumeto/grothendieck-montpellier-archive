# How the run worked: Q134x2_15_134-2_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_15_134-2_052

Page: cote 134-2, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 34 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 6 |
| SKELETON | 4 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 38 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 35 |

Changed without a close-up: P23 (none (G03 x1.00)).

## The log

```
2026-12-02 08:56:31 UTC  PLACES  places=40 pictures=6 his=0 placed_by_map=46
2026-12-02 08:57:48 UTC  CROP  P01 P01_c01.jpg scan_box=435,102,505,171 size=700x690
2026-12-02 08:57:48 UTC  CROP  P04 P04_c01.jpg scan_box=840,238,947,299 size=700x399
2026-12-02 08:57:48 UTC  CROP  P05 P05_c01.jpg scan_box=1505,246,1629,304 size=700x327
2026-12-02 08:57:48 UTC  CROP  P06 P06_c01.jpg scan_box=312,292,387,369 size=682x700
2026-12-02 08:57:48 UTC  CROP  P08 P08_c01.jpg scan_box=260,355,345,445 size=661x700
2026-12-02 08:57:48 UTC  CROP  P09 P09_c01.jpg scan_box=410,357,485,444 size=603x700
2026-12-02 08:57:48 UTC  CROP  P10 P10_c01.jpg scan_box=604,385,668,443 size=700x634
2026-12-02 08:57:49 UTC  CROP  P11 P11_c01.jpg scan_box=693,381,755,444 size=689x700
2026-12-02 08:57:49 UTC  CROP  P12 P12_c01.jpg scan_box=178,522,307,606 size=700x456
2026-12-02 08:57:49 UTC  CROP  P13 P13_c01.jpg scan_box=537,592,612,659 size=700x625
2026-12-02 08:57:49 UTC  CROP  P14 P14_c01.jpg scan_box=724,592,801,662 size=700x636
2026-12-02 08:57:49 UTC  CROP  P15 P15_c01.jpg scan_box=822,593,887,662 size=659x700
2026-12-02 08:57:49 UTC  CROP  P16 P16_c01.jpg scan_box=1360,603,1496,657 size=700x278
2026-12-02 08:57:50 UTC  CROP  P19 P19_c01.jpg scan_box=720,898,802,968 size=700x598
2026-12-02 08:57:50 UTC  CROP  P20 P20_c01.jpg scan_box=588,1046,644,1087 size=700x512
2026-12-02 08:57:50 UTC  CROP  P21 P21_c01.jpg scan_box=1051,1081,1179,1172 size=700x498
2026-12-02 08:57:50 UTC  CROP  P22 P22_c01.jpg scan_box=1141,1096,1281,1171 size=700x375
2026-12-02 08:57:50 UTC  CROP  P26 P26_c01.jpg scan_box=339,1301,491,1359 size=700x267
2026-12-02 08:57:50 UTC  CROP  P27 P27_c01.jpg scan_box=985,1293,1070,1374 size=700x667
2026-12-02 08:57:50 UTC  CROP  P28 P28_c01.jpg scan_box=845,1690,909,1762 size=622x700
2026-12-02 08:57:50 UTC  CROP  P29 P29_c01.jpg scan_box=557,1763,987,1833 size=700x114
2026-12-02 08:57:51 UTC  CROP  P29 P29_c02.jpg scan_box=995,1758,1371,1835 size=700x143
2026-12-02 08:57:51 UTC  CROP  P30 P30_c01.jpg scan_box=595,1850,706,1900 size=700x315
2026-12-02 08:57:51 UTC  CROP  P31 P31_c01.jpg scan_box=669,1850,775,1898 size=700x317
2026-12-02 08:57:51 UTC  CROP  P32 P32_c01.jpg scan_box=959,1901,1021,1968 size=648x700
2026-12-02 08:57:51 UTC  CROP  P33 P33_c01.jpg scan_box=1083,1900,1161,1972 size=700x646
2026-12-02 08:57:51 UTC  CROP  P34 P34_c01.jpg scan_box=279,1981,388,2029 size=700x308
2026-12-02 08:57:51 UTC  CROP  P35 P35_c01.jpg scan_box=358,1977,465,2030 size=700x347
2026-12-02 08:57:52 UTC  CROP  P36 P36_c01.jpg scan_box=631,1975,741,2031 size=700x356
2026-12-02 08:57:52 UTC  CROP  P37 P37_c01.jpg scan_box=939,1968,999,2030 size=677x700
2026-12-02 08:57:52 UTC  CROP  P38 P38_c01.jpg scan_box=1026,1965,1103,2034 size=700x627
2026-12-02 08:57:52 UTC  CROP  P39 P39_c01.jpg scan_box=1160,1972,1278,2050 size=700x463
2026-12-02 08:57:52 UTC  CROP  P40 P40_c01.jpg scan_box=1270,1972,1350,2052 size=700x700
2026-12-02 08:57:52 UTC  CROP  P42 P42_c01.jpg scan_box=1173,2050,1278,2104 size=700x360
2026-12-02 08:57:53 UTC  CROP  P43 P43_c01.jpg scan_box=292,2118,398,2172 size=700x357
2026-12-02 08:57:53 UTC  CROP  P44 P44_c01.jpg scan_box=578,2102,659,2167 size=700x562
2026-12-02 08:57:53 UTC  CROP  P45 P45_c01.jpg scan_box=1342,2120,1451,2178 size=700x372
2026-12-02 08:57:53 UTC  CROP  P46 P46_c01.jpg scan_box=1418,2120,1541,2180 size=700x341
2026-12-02 08:57:53 UTC  CROP  P51 P51_c01.jpg scan_box=156,367,276,528 size=522x700 on=page.jpg
2026-12-02 08:57:53 UTC  CROP  P52 P52_c01.jpg scan_box=32,487,416,716 size=700x417 on=page.jpg
2026-12-02 08:59:39 UTC  READINGS  places=40 letters=79 seen_sha256=8451ede5140d6977d24c7751552dc3df3e419805fcf02c32c2be1786942b0725
2026-12-02 09:01:13 UTC  CROP  P51 P51_c02.jpg scan_box=32,487,176,572 size=700x413 on=page.jpg
2026-12-02 09:01:14 UTC  CROP  X01 X01_c01.jpg scan_box=209,449,362,497 size=700x220 on=G01
2026-12-02 09:04:13 UTC  APPLY  places=40 changed=7 page_sha256=fa6ff134128d83055ae5893c56ee43960ec75b232683548e9cf7b0aee78185ee answers_sha256=2c69fc0efa80616141698fc4e3009fe63c9e9e468dddf8b7d5f1bb3f434065a3 unknown_commands=0
2026-12-02 09:04:13 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
