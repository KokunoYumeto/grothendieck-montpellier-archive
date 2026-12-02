# How the run worked: Q161x1_02_161-1_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_02_161-1_014

Page: cote 161-1, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 2 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 18 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |
| low | 11 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 27 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:16 UTC  PLACES  places=39 pictures=5 his=0 placed_by_map=40
2026-12-02 08:53:14 UTC  CROP  P01 P01_c01.jpg scan_box=484,255,836,344 size=700x177
2026-12-02 08:53:14 UTC  CROP  P01 P01_c02.jpg scan_box=496,390,859,482 size=700x177
2026-12-02 08:53:14 UTC  CROP  P01 P01_c03.jpg scan_box=912,395,1248,482 size=700x181
2026-12-02 08:53:15 UTC  CROP  P02 P02_c01.jpg scan_box=1344,393,1604,452 size=700x159
2026-12-02 08:53:15 UTC  CROP  P03 P03_c01.jpg scan_box=1474,429,1603,475 size=700x250
2026-12-02 08:53:15 UTC  CROP  P04 P04_c01.jpg scan_box=1385,439,1538,504 size=700x297
2026-12-02 08:53:15 UTC  CROP  P05 P05_c01.jpg scan_box=1490,464,1655,541 size=700x327
2026-12-02 08:53:15 UTC  CROP  P06 P06_c01.jpg scan_box=604,483,728,566 size=700x469
2026-12-02 08:53:15 UTC  CROP  P07 P07_c01.jpg scan_box=725,502,860,573 size=700x368
2026-12-02 08:53:15 UTC  CROP  P08 P08_c01.jpg scan_box=860,449,1174,527 size=700x174
2026-12-02 08:53:16 UTC  CROP  P09 P09_c01.jpg scan_box=231,574,702,663 size=700x132
2026-12-02 08:53:16 UTC  CROP  P11 P11_c01.jpg scan_box=1454,567,1646,654 size=700x317
2026-12-02 08:53:16 UTC  CROP  P12 P12_c01.jpg scan_box=1230,672,1346,730 size=700x350
2026-12-02 08:53:16 UTC  CROP  P13 P13_c01.jpg scan_box=252,731,377,809 size=700x437
2026-12-02 08:53:16 UTC  CROP  P14 P14_c01.jpg scan_box=414,733,538,808 size=700x423
2026-12-02 08:53:17 UTC  CROP  P15 P15_c01.jpg scan_box=745,714,1193,802 size=700x138
2026-12-02 08:53:17 UTC  CROP  P16 P16_c01.jpg scan_box=597,803,935,934 size=700x271
2026-12-02 08:53:17 UTC  CROP  P16 P16_c02.jpg scan_box=555,870,981,995 size=700x205
2026-12-02 08:53:17 UTC  CROP  P17 P17_c01.jpg scan_box=960,921,1593,1023 size=700x113
2026-12-02 08:53:17 UTC  CROP  P18 P18_c01.jpg scan_box=218,1006,807,1077 size=700x84
2026-12-02 08:53:17 UTC  CROP  P19 P19_c01.jpg scan_box=238,1060,877,1159 size=700x108
2026-12-02 08:53:17 UTC  CROP  P20 P20_c01.jpg scan_box=769,1091,855,1149 size=700x472
2026-12-02 08:53:18 UTC  CROP  P21 P21_c01.jpg scan_box=532,1162,685,1217 size=700x252
2026-12-02 08:53:18 UTC  CROP  P22 P22_c01.jpg scan_box=963,1140,1188,1219 size=700x246
2026-12-02 08:53:18 UTC  CROP  P23 P23_c01.jpg scan_box=1169,1210,1348,1288 size=700x305
2026-12-02 08:53:18 UTC  CROP  P24 P24_c01.jpg scan_box=912,1288,1008,1347 size=700x430
2026-12-02 08:53:18 UTC  CROP  P25 P25_c01.jpg scan_box=1070,1286,1266,1357 size=700x254
2026-12-02 08:53:18 UTC  CROP  P26 P26_c01.jpg scan_box=1379,1282,1654,1377 size=700x242
2026-12-02 08:53:19 UTC  CROP  P27 P27_c01.jpg scan_box=418,1360,687,1427 size=700x174
2026-12-02 08:53:19 UTC  CROP  P28 P28_c01.jpg scan_box=639,1416,887,1497 size=700x229
2026-12-02 08:53:19 UTC  CROP  P28 P28_c02.jpg scan_box=991,1414,1458,1493 size=700x118
2026-12-02 08:53:19 UTC  CROP  P29 P29_c01.jpg scan_box=457,1502,731,1574 size=700x184
2026-12-02 08:53:19 UTC  CROP  P30 P30_c01.jpg scan_box=1419,1507,1548,1600 size=700x505
2026-12-02 08:53:19 UTC  CROP  P30 P30_c02.jpg scan_box=272,1617,561,1700 size=700x201
2026-12-02 08:53:19 UTC  CROP  P31 P31_c01.jpg scan_box=829,1574,995,1687 size=700x477
2026-12-02 08:53:20 UTC  CROP  P32 P32_c01.jpg scan_box=280,1719,393,1797 size=700x483
2026-12-02 08:53:20 UTC  CROP  P33 P33_c01.jpg scan_box=888,1717,1022,1799 size=700x428
2026-12-02 08:53:20 UTC  CROP  P34 P34_c01.jpg scan_box=585,1786,865,1869 size=700x208
2026-12-02 08:53:20 UTC  CROP  P34 P34_c02.jpg scan_box=641,1861,954,1936 size=700x168
2026-12-02 08:53:20 UTC  CROP  P35 P35_c01.jpg scan_box=258,1985,424,2058 size=700x308
2026-12-02 08:53:20 UTC  CROP  P36 P36_c01.jpg scan_box=358,1918,925,2004 size=700x106
2026-12-02 08:53:21 UTC  CROP  P37 P37_c01.jpg scan_box=470,1988,527,2054 size=605x700
2026-12-02 08:53:21 UTC  CROP  P38 P38_c01.jpg scan_box=609,2053,838,2124 size=700x217
2026-12-02 08:53:21 UTC  CROP  P38 P38_c02.jpg scan_box=1031,2094,1242,2168 size=700x245
2026-12-02 08:53:21 UTC  CROP  P39 P39_c01.jpg scan_box=257,2164,484,2214 size=700x154
2026-12-02 08:53:21 UTC  CROP  P40 P40_c01.jpg scan_box=614,2160,1338,2220 size=700x58
2026-12-02 08:55:06 UTC  CROP  P04 P04_c02.jpg scan_box=1287,387,1657,539 size=700x288
2026-12-02 08:55:06 UTC  CROP  P40 P40_c02.jpg scan_box=741,2159,1074,2225 size=700x139
2026-12-02 08:56:58 UTC  READINGS  places=39 letters=77 seen_sha256=a33dc7c1cac6172a446f1cde9b3a4416a172623ac147d270edd74adf813079da
2026-12-02 09:01:29 UTC  APPLY  places=39 changed=12 page_sha256=b2f63678f543453bec628c2893e9400a5acca6e5501e44843d00769eb5fbf665 answers_sha256=60da4b4ecc4f9760160ef3c11c1c9498a890280e1daa0dce597e77d5dc52f553 unknown_commands=0
2026-12-02 09:01:29 UTC  DONE  all conditions hold
2026-12-02 09:03:09 UTC  DONE  all conditions hold
```
