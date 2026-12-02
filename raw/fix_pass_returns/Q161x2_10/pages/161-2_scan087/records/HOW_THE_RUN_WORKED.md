# How the run worked: Q161x2_10_161-2_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_10_161-2_087

Page: cote 161-2, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 27 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:31 UTC  PLACES  places=33 pictures=8 his=0 placed_by_map=42
2026-12-02 08:22:20 UTC  CROP  P01 P01_c01.jpg scan_box=506,182,655,246 size=700x301
2026-12-02 08:22:20 UTC  CROP  P02 P02_c01.jpg scan_box=200,241,290,324 size=700x646
2026-12-02 08:22:21 UTC  CROP  P03 P03_c01.jpg scan_box=1296,264,1391,299 size=700x258
2026-12-02 08:22:21 UTC  CROP  P04 P04_c01.jpg scan_box=1375,295,1673,342 size=700x110
2026-12-02 08:22:21 UTC  CROP  P05 P05_c01.jpg scan_box=845,381,947,435 size=700x371
2026-12-02 08:22:21 UTC  CROP  P06 P06_c01.jpg scan_box=465,435,802,516 size=700x168
2026-12-02 08:22:21 UTC  CROP  P09 P09_c01.jpg scan_box=1250,436,1652,511 size=700x131
2026-12-02 08:22:21 UTC  CROP  P10 P10_c01.jpg scan_box=1209,496,1652,572 size=700x120
2026-12-02 08:22:22 UTC  CROP  P11 P11_c01.jpg scan_box=269,529,519,597 size=700x190
2026-12-02 08:22:22 UTC  CROP  P12 P12_c01.jpg scan_box=661,655,1395,752 size=700x93
2026-12-02 08:22:22 UTC  CROP  P12 P12_c02.jpg scan_box=339,716,869,780 size=700x85
2026-12-02 08:22:22 UTC  CROP  P13 P13_c01.jpg scan_box=321,777,605,864 size=700x214
2026-12-02 08:22:22 UTC  CROP  P15 P15_c01.jpg scan_box=1124,788,1407,845 size=700x141
2026-12-02 08:22:22 UTC  CROP  P18 P18_c01.jpg scan_box=875,993,1496,1090 size=700x109
2026-12-02 08:22:23 UTC  CROP  P19 P19_c01.jpg scan_box=465,1064,652,1167 size=700x386
2026-12-02 08:22:23 UTC  CROP  P20 P20_c01.jpg scan_box=827,1058,1023,1178 size=700x429
2026-12-02 08:22:23 UTC  CROP  P21 P21_c01.jpg scan_box=1059,1056,1297,1157 size=700x297
2026-12-02 08:22:23 UTC  CROP  P22 P22_c01.jpg scan_box=1032,1170,1373,1267 size=700x199
2026-12-02 08:22:23 UTC  CROP  P24 P24_c01.jpg scan_box=1178,1263,1391,1328 size=700x214
2026-12-02 08:22:23 UTC  CROP  P27 P27_c01.jpg scan_box=715,1386,920,1458 size=700x246
2026-12-02 08:22:24 UTC  CROP  P27 P27_c02.jpg scan_box=1086,1392,1717,1468 size=700x84
2026-12-02 08:22:24 UTC  CROP  P28 P28_c01.jpg scan_box=903,1473,985,1518 size=700x384
2026-12-02 08:22:24 UTC  CROP  P30 P30_c01.jpg scan_box=763,1528,850,1595 size=700x539
2026-12-02 08:22:24 UTC  CROP  P31 P31_c01.jpg scan_box=425,1595,530,1652 size=700x380
2026-12-02 08:22:24 UTC  CROP  P34 P34_c01.jpg scan_box=1037,1749,1106,1814 size=700x659
2026-12-02 08:22:24 UTC  CROP  P35 P35_c01.jpg scan_box=1390,1751,1467,1814 size=700x573
2026-12-02 08:22:25 UTC  CROP  P36 P36_c01.jpg scan_box=580,1821,649,1878 size=700x578
2026-12-02 08:22:25 UTC  CROP  P37 P37_c01.jpg scan_box=196,1889,460,2035 size=700x387 on=page.jpg
2026-12-02 08:22:25 UTC  CROP  P38 P38_c01.jpg scan_box=1015,1948,1226,2016 size=700x226
2026-12-02 08:22:25 UTC  CROP  P39 P39_c01.jpg scan_box=1281,1947,1558,2026 size=700x200
2026-12-02 08:22:25 UTC  CROP  P40 P40_c01.jpg scan_box=535,2026,867,2085 size=700x124
2026-12-02 08:22:25 UTC  CROP  P42 P42_c01.jpg scan_box=856,2074,1183,2191 size=700x250
2026-12-02 08:22:26 UTC  CROP  P42 P42_c02.jpg scan_box=1315,2076,1669,2180 size=700x206
2026-12-02 08:22:26 UTC  CROP  P43 P43_c01.jpg scan_box=3,836,326,1418 size=388x700 on=page.jpg
2026-12-02 08:22:26 UTC  CROP  P44 P44_c01.jpg scan_box=40,1529,388,1938 size=596x700
2026-12-02 08:22:26 UTC  CROP  P45 P45_c01.jpg scan_box=39,1894,422,2158 size=700x483
2026-12-02 08:22:26 UTC  CROP  P45 P45_c02.jpg scan_box=7,1936,405,2204 size=700x471 on=page.jpg
2026-12-02 08:24:34 UTC  CROP  P42 P42_c03.jpg scan_box=1043,2092,1333,2209 size=700x282
2026-12-02 08:24:34 UTC  CROP  P43 P43_c02.jpg scan_box=0,981,338,1512 size=446x700 on=page.jpg
2026-12-02 08:24:34 UTC  CROP  P44 P44_c02.jpg scan_box=3,1445,444,1913 size=660x700 on=page.jpg
2026-12-02 08:24:34 UTC  CROP  P45 P45_c03.jpg scan_box=7,1582,491,2223 size=529x700 on=page.jpg
2026-12-02 08:26:48 UTC  READINGS  places=33 letters=66 seen_sha256=9b79903c252bec36006355fc845f34d585a07f0610c487852b5f1c170275ce74
2026-12-02 08:28:10 UTC  CROP  P22 P22_c02.jpg scan_box=980,1204,1098,1260 size=700x332
2026-12-02 08:28:10 UTC  CROP  X01 X01_c01.jpg scan_box=925,290,1194,341 size=700x133 on=G01
2026-12-02 08:31:04 UTC  APPLY  places=33 changed=13 page_sha256=aaf2c5398ad423ea7b12848ab7b6bbb78cf0a913e8afcbcdc163e99e72c1929d answers_sha256=2e49db82390e1b7eb7d9b6adca25c2e41735275bc25ade7f506fd152eae25e9e unknown_commands=0
2026-12-02 08:31:04 UTC  DONE  all conditions hold
2026-12-02 09:03:37 UTC  DONE  all conditions hold
```
