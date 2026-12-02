# How the run worked: Q93_01_93_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_01_93_139

Page: cote 93, scan 139. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 17 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 23 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:34 UTC  PLACES  places=39 pictures=7 his=0 placed_by_map=40
2026-12-02 09:09:22 UTC  CROP  P02 P02_c01.jpg scan_box=303,22,862,80 size=700x73
2026-12-02 09:09:22 UTC  CROP  P03 P03_c01.jpg scan_box=345,183,524,272 size=700x348
2026-12-02 09:09:22 UTC  CROP  P05 P05_c01.jpg scan_box=393,241,1094,304 size=700x63
2026-12-02 09:09:23 UTC  CROP  P06 P06_c01.jpg scan_box=497,347,852,466 size=700x235
2026-12-02 09:09:23 UTC  CROP  P07 P07_c01.jpg scan_box=1007,343,1413,409 size=700x114
2026-12-02 09:09:23 UTC  CROP  P07 P07_c02.jpg scan_box=1028,394,1495,480 size=700x129
2026-12-02 09:09:23 UTC  CROP  P08 P08_c01.jpg scan_box=616,441,1361,529 size=700x83
2026-12-02 09:09:23 UTC  CROP  P10 P10_c01.jpg scan_box=433,614,551,664 size=700x297
2026-12-02 09:09:23 UTC  CROP  P11 P11_c01.jpg scan_box=708,581,896,662 size=700x302
2026-12-02 09:09:23 UTC  CROP  P15 P15_c01.jpg scan_box=679,741,817,829 size=700x446
2026-12-02 09:09:24 UTC  CROP  P16 P16_c01.jpg scan_box=840,739,1028,818 size=700x294
2026-12-02 09:09:24 UTC  CROP  P17 P17_c01.jpg scan_box=341,829,605,915 size=700x228
2026-12-02 09:09:24 UTC  CROP  P18 P18_c01.jpg scan_box=1042,818,1138,902 size=700x612
2026-12-02 09:09:24 UTC  CROP  P19 P19_c01.jpg scan_box=1132,819,1241,899 size=700x514
2026-12-02 09:09:24 UTC  CROP  P20 P20_c01.jpg scan_box=1191,825,1340,897 size=700x338 on=G03
2026-12-02 09:09:24 UTC  CROP  P21 P21_c01.jpg scan_box=1097,777,1496,898 size=700x212 on=G03
2026-12-02 09:09:25 UTC  CROP  P22 P22_c01.jpg scan_box=532,910,1041,996 size=700x118
2026-12-02 09:09:25 UTC  CROP  P23 P23_c01.jpg scan_box=659,1058,972,1138 size=700x179
2026-12-02 09:09:25 UTC  CROP  P23 P23_c02.jpg scan_box=1072,1042,1465,1126 size=700x150
2026-12-02 09:09:51 UTC  CROP  P25 P25_c01.jpg scan_box=978,1326,1156,1393 size=700x263
2026-12-02 09:09:51 UTC  CROP  P26 P26_c01.jpg scan_box=240,1437,561,1516 size=700x172
2026-12-02 09:09:51 UTC  CROP  P27 P27_c01.jpg scan_box=571,1420,870,1497 size=700x180
2026-12-02 09:09:51 UTC  CROP  P28 P28_c01.jpg scan_box=1032,1406,1302,1478 size=700x187
2026-12-02 09:09:51 UTC  CROP  P29 P29_c01.jpg scan_box=240,1521,1059,1589 size=700x58
2026-12-02 09:09:51 UTC  CROP  P31 P31_c01.jpg scan_box=233,1668,427,1720 size=700x188
2026-12-02 09:09:52 UTC  CROP  P32 P32_c01.jpg scan_box=484,1690,861,1772 size=700x152
2026-12-02 09:09:52 UTC  CROP  P33 P33_c01.jpg scan_box=243,1841,473,1936 size=700x289
2026-12-02 09:09:52 UTC  CROP  P34 P34_c01.jpg scan_box=826,1819,1447,1900 size=700x91
2026-12-02 09:09:52 UTC  CROP  P35 P35_c01.jpg scan_box=448,1911,778,2019 size=700x229
2026-12-02 09:09:52 UTC  CROP  P36 P36_c01.jpg scan_box=1225,1963,1411,2026 size=700x237
2026-12-02 09:09:52 UTC  CROP  P37 P37_c01.jpg scan_box=467,2016,605,2101 size=700x431
2026-12-02 09:09:53 UTC  CROP  P38 P38_c01.jpg scan_box=786,1999,1404,2077 size=700x88
2026-12-02 09:09:53 UTC  CROP  P39 P39_c01.jpg scan_box=259,2113,317,2169 size=700x676
2026-12-02 09:09:53 UTC  CROP  P40 P40_c01.jpg scan_box=349,2107,459,2187 size=700x509
2026-12-02 09:09:53 UTC  CROP  P41 P41_c01.jpg scan_box=13,908,439,1070 size=700x266 on=G04
2026-12-02 09:09:53 UTC  CROP  P41 P41_c02.jpg scan_box=26,1056,215,1179 size=700x456 on=G04
2026-12-02 09:09:53 UTC  CROP  P42 P42_c01.jpg scan_box=26,1502,178,2168 size=160x700 on=G06
2026-12-02 09:09:53 UTC  CROP  P43 P43_c01.jpg scan_box=342,317,1010,505 size=700x197 on=page.jpg
2026-12-02 09:16:47 UTC  CROP  P04 P04_c01.jpg scan_box=749,190,1092,247 size=700x116
2026-12-02 09:16:47 UTC  CROP  P06 P06_c02.jpg scan_box=495,391,871,471 size=700x149
2026-12-02 09:16:48 UTC  CROP  P23 P23_c03.jpg scan_box=826,1069,885,1139 size=590x700
2026-12-02 09:16:48 UTC  CROP  P29 P29_c02.jpg scan_box=313,1507,928,1591 size=700x96
2026-12-02 09:16:48 UTC  CROP  P31 P31_c02.jpg scan_box=223,1624,435,1682 size=700x192 on=G06
2026-12-02 09:16:48 UTC  CROP  P43 P43_c02.jpg scan_box=994,348,1492,477 size=700x181 on=G02
2026-12-02 09:16:48 UTC  CROP  P02 P02_c02.jpg scan_box=170,43,307,125 size=700x419 on=G01
2026-12-02 09:16:48 UTC  CROP  P13 P13_c01.jpg scan_box=142,705,710,755 size=700x62 on=G03
2026-12-02 09:17:52 UTC  READINGS  places=39 letters=78 seen_sha256=756f97edf66507d11ea9c13c9ea6d8f4e75de0fff44c5b8c0a4af0f905f474fb
2026-12-02 09:20:05 UTC  CROP  P05 P05_c02.jpg scan_box=687,236,832,284 size=700x232
2026-12-02 09:23:22 UTC  APPLY  places=39 changed=14 page_sha256=c2831fc7b10ff23aac624b132afa853ab9f8a7ad5fbd7b6f3034ef69560a3752 answers_sha256=84430c1cbdf255d3745800096bf44ce7df4b0fdd87e493e901a739e3efaa8ac6 unknown_commands=0
2026-12-02 09:23:22 UTC  DONE  all conditions hold
2026-12-02 09:49:50 UTC  APPLY  places=39 changed=14 page_sha256=c2831fc7b10ff23aac624b132afa853ab9f8a7ad5fbd7b6f3034ef69560a3752 answers_sha256=84430c1cbdf255d3745800096bf44ce7df4b0fdd87e493e901a739e3efaa8ac6 unknown_commands=0
2026-12-02 09:49:50 UTC  DONE  all conditions hold
2026-12-02 09:51:47 UTC  DONE  all conditions hold
```
