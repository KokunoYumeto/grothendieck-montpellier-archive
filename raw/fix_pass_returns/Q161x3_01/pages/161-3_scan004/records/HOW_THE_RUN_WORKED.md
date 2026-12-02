# How the run worked: Q161x3_01_161-3_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_01_161-3_004

Page: cote 161-3, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 29 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 19 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:30 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=45
2026-12-02 09:03:03 UTC  CROP  P01 P01_c01.jpg scan_box=382,180,446,224 size=700x481
2026-12-02 09:03:03 UTC  CROP  P02 P02_c01.jpg scan_box=1344,178,1483,227 size=700x247
2026-12-02 09:03:03 UTC  CROP  P03 P03_c01.jpg scan_box=544,232,776,273 size=700x124
2026-12-02 09:03:03 UTC  CROP  P04 P04_c01.jpg scan_box=1406,298,1559,338 size=700x183
2026-12-02 09:03:04 UTC  CROP  P05 P05_c01.jpg scan_box=713,414,977,461 size=700x125
2026-12-02 09:03:04 UTC  CROP  P06 P06_c01.jpg scan_box=1143,409,1390,464 size=700x156
2026-12-02 09:03:04 UTC  CROP  P07 P07_c01.jpg scan_box=1408,531,1592,584 size=700x202
2026-12-02 09:03:04 UTC  CROP  P08 P08_c01.jpg scan_box=970,591,1108,638 size=700x238
2026-12-02 09:03:04 UTC  CROP  P09 P09_c01.jpg scan_box=590,647,937,723 size=700x153
2026-12-02 09:03:05 UTC  CROP  P10 P10_c01.jpg scan_box=1385,646,1702,704 size=700x128
2026-12-02 09:03:05 UTC  CROP  P12 P12_c01.jpg scan_box=1061,678,1478,757 size=700x133
2026-12-02 09:03:05 UTC  CROP  P14 P14_c01.jpg scan_box=1387,711,1591,768 size=700x196
2026-12-02 09:03:05 UTC  CROP  P16 P16_c01.jpg scan_box=1491,764,1634,813 size=700x240
2026-12-02 09:03:05 UTC  CROP  P17 P17_c01.jpg scan_box=1010,811,1104,870 size=700x439
2026-12-02 09:03:05 UTC  CROP  P18 P18_c01.jpg scan_box=599,927,836,998 size=700x210
2026-12-02 09:03:06 UTC  CROP  P20 P20_c01.jpg scan_box=595,996,859,1055 size=700x156
2026-12-02 09:03:06 UTC  CROP  P21 P21_c01.jpg scan_box=818,1070,1159,1123 size=700x109
2026-12-02 09:03:06 UTC  CROP  P22 P22_c01.jpg scan_box=151,1330,859,1393 size=700x62
2026-12-02 09:03:06 UTC  CROP  P23 P23_c01.jpg scan_box=152,1337,419,1393 size=700x147
2026-12-02 09:03:06 UTC  CROP  P27 P27_c01.jpg scan_box=279,1536,338,1604 size=607x700
2026-12-02 09:03:07 UTC  CROP  P28 P28_c01.jpg scan_box=891,1517,1224,1603 size=700x181
2026-12-02 09:03:07 UTC  CROP  P29 P29_c01.jpg scan_box=791,1591,1286,1671 size=700x113
2026-12-02 09:03:07 UTC  CROP  P30 P30_c01.jpg scan_box=358,1676,584,1726 size=700x155
2026-12-02 09:03:07 UTC  CROP  P31 P31_c01.jpg scan_box=642,1676,1154,1736 size=700x82
2026-12-02 09:03:07 UTC  CROP  P32 P32_c01.jpg scan_box=327,1750,391,1805 size=700x602
2026-12-02 09:03:07 UTC  CROP  P34 P34_c01.jpg scan_box=1101,1712,1676,1765 size=700x65
2026-12-02 09:03:08 UTC  CROP  P35 P35_c01.jpg scan_box=844,1867,1329,1941 size=700x107
2026-12-02 09:03:08 UTC  CROP  P40 P40_c01.jpg scan_box=1477,2012,1659,2079 size=700x258
2026-12-02 09:03:08 UTC  CROP  P44 P44_c01.jpg scan_box=1395,2143,1481,2208 size=700x529
2026-12-02 09:03:08 UTC  CROP  P46 P46_c01.jpg scan_box=47,561,218,634 size=700x299 on=G02
2026-12-02 09:03:08 UTC  CROP  P47 P47_c01.jpg scan_box=38,891,242,955 size=700x220 on=G03
2026-12-02 09:04:40 UTC  READINGS  places=36 letters=70 seen_sha256=8e65a67abe75059484a750fd2978c0f56f6f51d8f9063456eb8a70b215232703
2026-12-02 09:05:52 UTC  CROP  P10 P10_c02.jpg scan_box=1439,645,1539,736 size=700x637
2026-12-02 09:05:52 UTC  CROP  P23 P23_c02.jpg scan_box=194,1385,343,1471 size=700x404
2026-12-02 09:05:52 UTC  CROP  P26 P26_c01.jpg scan_box=1138,1461,1294,1533 size=700x323
2026-12-02 09:05:52 UTC  CROP  P35 P35_c02.jpg scan_box=685,1876,765,1929 size=700x464
2026-12-02 09:05:52 UTC  CROP  X01 X01_c01.jpg scan_box=905,1748,1395,1810 size=700x89 on=G05
2026-12-02 09:05:53 UTC  CROP  X02 X02_c01.jpg scan_box=552,2018,749,2076 size=700x206 on=G06
2026-12-02 09:05:53 UTC  CROP  X03 X03_c01.jpg scan_box=1021,2094,1201,2150 size=700x218 on=G06
2026-12-02 09:05:53 UTC  CROP  X04 X04_c01.jpg scan_box=358,2146,527,2210 size=700x265 on=G06
2026-12-02 09:05:53 UTC  CROP  X05 X05_c01.jpg scan_box=1588,2156,1708,2204 size=700x280 on=G06
2026-12-02 09:16:50 UTC  APPLY  places=36 changed=18 page_sha256=76c0a90fb394798217bcc4a895883a9b3eeacb9a10f0af4ee43329b345970d33 answers_sha256=72830b83f993dfc5a527f0b666639d225d461abcda397d10d549f424ab483927 unknown_commands=0
2026-12-02 09:16:50 UTC  DONE  all conditions hold
2026-12-02 09:42:42 UTC  DONE  all conditions hold
2026-12-02 09:46:16 UTC  DONE  all conditions hold
```
