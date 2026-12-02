# How the run worked: Q161x1_03_161-1_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_03_161-1_016

Page: cote 161-1, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 34 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 37 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 37 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:40 UTC  PLACES  places=47 pictures=6 his=0 placed_by_map=52
2026-12-02 08:18:34 UTC  CROP  P02 P02_c01.jpg scan_box=1366,115,1438,167 size=700x506
2026-12-02 08:18:34 UTC  CROP  P03 P03_c01.jpg scan_box=607,165,670,217 size=700x578
2026-12-02 08:18:34 UTC  CROP  P04 P04_c01.jpg scan_box=1567,175,1656,222 size=700x370
2026-12-02 08:18:35 UTC  CROP  P05 P05_c01.jpg scan_box=808,232,903,287 size=700x405
2026-12-02 08:18:35 UTC  CROP  P06 P06_c01.jpg scan_box=46,291,178,345 size=700x286
2026-12-02 08:18:35 UTC  CROP  P08 P08_c01.jpg scan_box=485,436,615,490 size=700x291
2026-12-02 08:18:35 UTC  CROP  P09 P09_c01.jpg scan_box=1077,435,1168,485 size=700x385
2026-12-02 08:18:35 UTC  CROP  P12 P12_c01.jpg scan_box=1186,489,1296,544 size=700x350
2026-12-02 08:18:36 UTC  CROP  P13 P13_c01.jpg scan_box=341,542,753,611 size=700x117
2026-12-02 08:18:36 UTC  CROP  P14 P14_c01.jpg scan_box=894,553,1056,599 size=700x199
2026-12-02 08:18:36 UTC  CROP  P15 P15_c01.jpg scan_box=715,616,929,686 size=700x229
2026-12-02 08:18:36 UTC  CROP  P16 P16_c01.jpg scan_box=809,702,885,750 size=700x442
2026-12-02 08:18:36 UTC  CROP  P17 P17_c01.jpg scan_box=172,801,583,867 size=700x112 on=G03
2026-12-02 08:18:36 UTC  CROP  P18 P18_c01.jpg scan_box=1326,803,1612,866 size=700x154 on=G03
2026-12-02 08:19:10 UTC  CROP  P19 P19_c01.jpg scan_box=332,872,379,929 size=577x700
2026-12-02 08:19:10 UTC  CROP  P20 P20_c01.jpg scan_box=390,872,451,919 size=700x539
2026-12-02 08:19:10 UTC  CROP  P21 P21_c01.jpg scan_box=756,856,978,1018 size=700x511
2026-12-02 08:19:10 UTC  CROP  P22 P22_c01.jpg scan_box=1141,876,1307,953 size=700x325
2026-12-02 08:19:10 UTC  CROP  P23 P23_c01.jpg scan_box=1313,871,1443,958 size=700x468
2026-12-02 08:19:10 UTC  CROP  P24 P24_c01.jpg scan_box=1445,869,1683,934 size=700x191
2026-12-02 08:19:11 UTC  CROP  P25 P25_c01.jpg scan_box=869,1008,992,1080 size=700x410
2026-12-02 08:19:11 UTC  CROP  P26 P26_c01.jpg scan_box=107,1030,374,1088 size=700x152
2026-12-02 08:19:11 UTC  CROP  P27 P27_c01.jpg scan_box=154,1097,311,1213 size=700x517
2026-12-02 08:19:11 UTC  CROP  P28 P28_c01.jpg scan_box=300,1101,351,1201 size=357x700
2026-12-02 08:19:11 UTC  CROP  P29 P29_c01.jpg scan_box=1321,1091,1691,1175 size=700x159
2026-12-02 08:19:11 UTC  CROP  P30 P30_c01.jpg scan_box=1066,1172,1133,1232 size=700x627
2026-12-02 08:19:12 UTC  CROP  P31 P31_c01.jpg scan_box=634,1302,958,1385 size=700x179
2026-12-02 08:19:12 UTC  CROP  P33 P33_c01.jpg scan_box=970,1437,1051,1490 size=700x458
2026-12-02 08:19:12 UTC  CROP  P34 P34_c01.jpg scan_box=772,1499,852,1552 size=700x464
2026-12-02 08:19:12 UTC  CROP  P35 P35_c01.jpg scan_box=1176,1481,1264,1531 size=700x398
2026-12-02 08:19:12 UTC  CROP  P36 P36_c01.jpg scan_box=212,1618,397,1700 size=700x310
2026-12-02 08:19:12 UTC  CROP  P37 P37_c01.jpg scan_box=1379,1584,1517,1659 size=700x380
2026-12-02 08:19:12 UTC  CROP  P38 P38_c01.jpg scan_box=1391,1629,1480,1677 size=700x378
2026-12-02 08:19:36 UTC  CROP  P39 P39_c01.jpg scan_box=1529,1693,1590,1763 size=610x700
2026-12-02 08:19:36 UTC  CROP  P42 P42_c01.jpg scan_box=1261,1763,1339,1805 size=700x377
2026-12-02 08:19:36 UTC  CROP  P43 P43_c01.jpg scan_box=1389,1764,1554,1824 size=700x255
2026-12-02 08:19:36 UTC  CROP  P45 P45_c01.jpg scan_box=1008,1829,1345,1886 size=700x118
2026-12-02 08:19:36 UTC  CROP  P46 P46_c01.jpg scan_box=1468,1815,1638,1874 size=700x243
2026-12-02 08:19:36 UTC  CROP  P47 P47_c01.jpg scan_box=1609,1826,1677,1875 size=700x504
2026-12-02 08:19:37 UTC  CROP  P48 P48_c01.jpg scan_box=255,1868,835,1916 size=700x58
2026-12-02 08:19:37 UTC  CROP  P49 P49_c01.jpg scan_box=465,1889,627,1953 size=700x277
2026-12-02 08:19:37 UTC  CROP  P50 P50_c01.jpg scan_box=1296,1882,1356,1945 size=667x700
2026-12-02 08:19:37 UTC  CROP  P51 P51_c01.jpg scan_box=1435,2057,1535,2144 size=700x609
2026-12-02 08:19:37 UTC  CROP  P52 P52_c01.jpg scan_box=1456,2014,1498,2066 size=565x700
2026-12-02 08:19:38 UTC  CROP  P53 P53_c01.jpg scan_box=1452,1962,1512,2024 size=677x700
2026-12-02 08:19:38 UTC  CROP  P54 P54_c01.jpg scan_box=1263,1991,1342,2040 size=700x434
2026-12-02 08:19:38 UTC  CROP  P55 P55_c01.jpg scan_box=1165,1994,1259,2041 size=700x350
2026-12-02 08:21:41 UTC  READINGS  places=47 letters=94 seen_sha256=ea781dc24ea68014f44d92b9bafd1534dbac839a3fc7112680fc2ecaf5fcbc88
2026-12-02 08:23:46 UTC  CROP  P03 P03_c02.jpg scan_box=663,181,727,222 size=700x448
2026-12-02 08:23:47 UTC  CROP  P52 P52_c02.jpg scan_box=1455,1967,1517,2023 size=700x632
2026-12-02 08:23:47 UTC  CROP  P53 P53_c02.jpg scan_box=1275,1994,1327,2040 size=700x619
2026-12-02 08:23:47 UTC  CROP  P54 P54_c02.jpg scan_box=1167,1994,1221,2039 size=700x583
2026-12-02 08:23:47 UTC  CROP  P55 P55_c02.jpg scan_box=1275,1936,1318,1971 size=700x570
2026-12-02 08:23:47 UTC  CROP  X01 X01_c01.jpg scan_box=762,548,893,604 size=700x299 on=G02
2026-12-02 08:26:10 UTC  APPLY  places=47 changed=10 page_sha256=187a357bdb93492d606daca12e50949f16851aca1d938e3957dd8b448dcf3009 answers_sha256=858ef27b9d97620ea712e023184b152067b1d50255f1b826fae2d35953955367 unknown_commands=0
2026-12-02 08:26:10 UTC  DONE  all conditions hold
2026-12-02 08:47:27 UTC  DONE  all conditions hold
2026-12-02 08:49:24 UTC  DONE  all conditions hold
```
