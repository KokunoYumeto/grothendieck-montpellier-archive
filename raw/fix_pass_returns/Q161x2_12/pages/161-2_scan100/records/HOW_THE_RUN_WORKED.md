# How the run worked: Q161x2_12_161-2_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_12_161-2_100

Page: cote 161-2, scan 100. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 25 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:51 UTC  PLACES  places=34 pictures=7 his=0 placed_by_map=38
2026-12-02 08:36:15 UTC  CROP  P02 P02_c01.jpg scan_box=1217,138,1346,263 size=700x678
2026-12-02 08:36:16 UTC  CROP  P03 P03_c01.jpg scan_box=228,325,368,419 size=700x470
2026-12-02 08:36:16 UTC  CROP  P04 P04_c01.jpg scan_box=643,425,808,495 size=700x297
2026-12-02 08:36:16 UTC  CROP  P04 P04_c02.jpg scan_box=990,394,1059,457 size=700x639
2026-12-02 08:36:17 UTC  CROP  P06 P06_c01.jpg scan_box=668,551,833,624 size=700x310
2026-12-02 08:36:17 UTC  CROP  P06 P06_c02.jpg scan_box=1028,521,1317,604 size=700x201
2026-12-02 08:36:17 UTC  CROP  P08 P08_c01.jpg scan_box=598,658,1089,751 size=700x133
2026-12-02 08:36:17 UTC  CROP  P09 P09_c01.jpg scan_box=609,744,1114,877 size=700x184
2026-12-02 08:36:18 UTC  CROP  P10 P10_c01.jpg scan_box=196,882,808,1014 size=700x151
2026-12-02 08:36:18 UTC  CROP  P11 P11_c01.jpg scan_box=166,1006,690,1078 size=700x96
2026-12-02 08:36:18 UTC  CROP  P12 P12_c01.jpg scan_box=1316,1082,1579,1226 size=700x383
2026-12-02 08:36:19 UTC  CROP  P12 P12_c02.jpg scan_box=727,1147,1087,1241 size=700x183
2026-12-02 08:36:19 UTC  CROP  P13 P13_c01.jpg scan_box=1080,1318,1505,1425 size=700x176 on=G04
2026-12-02 08:36:19 UTC  CROP  P14 P14_c01.jpg scan_box=225,1434,452,1498 size=700x197
2026-12-02 08:36:19 UTC  CROP  P16 P16_c01.jpg scan_box=1510,1417,1654,1506 size=700x433
2026-12-02 08:36:19 UTC  CROP  P17 P17_c01.jpg scan_box=655,1496,899,1565 size=700x198
2026-12-02 08:36:20 UTC  CROP  P18 P18_c01.jpg scan_box=1164,1471,1422,1555 size=700x228
2026-12-02 08:36:20 UTC  CROP  P19 P19_c01.jpg scan_box=261,1572,541,1647 size=700x188
2026-12-02 08:36:20 UTC  CROP  P20 P20_c01.jpg scan_box=679,1594,1062,1669 size=700x137
2026-12-02 08:36:20 UTC  CROP  P21 P21_c01.jpg scan_box=652,1625,885,1701 size=700x228
2026-12-02 08:36:20 UTC  CROP  P22 P22_c01.jpg scan_box=368,1674,712,1784 size=700x224
2026-12-02 08:36:20 UTC  CROP  P23 P23_c01.jpg scan_box=498,1716,688,1774 size=700x214
2026-12-02 08:36:21 UTC  CROP  P24 P24_c01.jpg scan_box=1062,1665,1474,1772 size=700x182
2026-12-02 08:36:21 UTC  CROP  P25 P25_c01.jpg scan_box=399,1775,855,1846 size=700x109
2026-12-02 08:36:21 UTC  CROP  P26 P26_c01.jpg scan_box=404,1823,733,1875 size=700x111
2026-12-02 08:36:21 UTC  CROP  P27 P27_c01.jpg scan_box=1456,1738,1655,1860 size=700x429
2026-12-02 08:36:21 UTC  CROP  P28 P28_c01.jpg scan_box=368,1845,702,1909 size=700x134
2026-12-02 08:36:22 UTC  CROP  P29 P29_c01.jpg scan_box=803,1820,935,1917 size=700x514
2026-12-02 08:36:22 UTC  CROP  P30 P30_c01.jpg scan_box=956,1821,1050,1910 size=700x663
2026-12-02 08:36:22 UTC  CROP  P32 P32_c01.jpg scan_box=894,1916,1150,1984 size=700x186
2026-12-02 08:36:22 UTC  CROP  P33 P33_c01.jpg scan_box=1170,1911,1257,1995 size=700x676
2026-12-02 08:36:23 UTC  CROP  P34 P34_c01.jpg scan_box=1262,1897,1546,1995 size=700x242
2026-12-02 08:36:23 UTC  CROP  P35 P35_c01.jpg scan_box=263,1985,400,2052 size=700x342
2026-12-02 08:36:23 UTC  CROP  P36 P36_c01.jpg scan_box=426,1998,678,2066 size=700x189
2026-12-02 08:36:23 UTC  CROP  P37 P37_c01.jpg scan_box=732,1998,1007,2059 size=700x155
2026-12-02 08:36:23 UTC  CROP  P38 P38_c01.jpg scan_box=1400,2030,1596,2140 size=700x393
2026-12-02 08:36:23 UTC  CROP  P39 P39_c01.jpg scan_box=26,1639,306,1997 size=547x700
2026-12-02 08:37:08 UTC  CROP  P10 P10_c02.jpg scan_box=777,872,1308,1012 size=700x185
2026-12-02 08:37:08 UTC  CROP  P20 P20_c02.jpg scan_box=955,1595,1655,1669 size=700x74
2026-12-02 08:37:08 UTC  CROP  P39 P39_c02.jpg scan_box=24,1806,330,1991 size=700x423
2026-12-02 08:38:47 UTC  READINGS  places=34 letters=68 seen_sha256=a0e54bd6f5efc3b67c0a91976d80a74bfa72cf7b6afd15bf04fe0dfa06307dd1
2026-12-02 08:43:48 UTC  APPLY  places=34 changed=12 page_sha256=a0058e5c3f4235ba619ae59585b7bca23215a620b7c8051c9326ff2f2769e694 answers_sha256=e69c9c19c131d6cb146a97cafc5fd47dcb77b9490996711285d2a5320c20fc0d unknown_commands=0
2026-12-02 08:43:48 UTC  DONE  all conditions hold
2026-12-02 08:59:33 UTC  APPLY  places=34 changed=12 page_sha256=a0058e5c3f4235ba619ae59585b7bca23215a620b7c8051c9326ff2f2769e694 answers_sha256=f6075feaa16c12dcacc21b08a13b3761a34210c7f608a20f6181e53f79ac7f3f unknown_commands=0
2026-12-02 08:59:33 UTC  DONE  all conditions hold
2026-12-02 09:03:47 UTC  DONE  all conditions hold
```
