# How the run worked: FIXA75_77_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA75_77_011

Page: cote 77, scan 11. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 16 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:30:17 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-01 15:30:48 UTC  CROP  P01 P01_c01.jpg scan_box=465,15,678,69 size=700x177
2026-12-01 15:30:48 UTC  CROP  P04 P04_c01.jpg scan_box=953,38,1062,153 size=663x700
2026-12-01 15:30:48 UTC  CROP  P05 P05_c01.jpg scan_box=1415,53,1632,143 size=700x290
2026-12-01 15:30:48 UTC  CROP  P06 P06_c01.jpg scan_box=628,123,1025,217 size=700x166
2026-12-01 15:30:48 UTC  CROP  P07 P07_c01.jpg scan_box=689,219,995,293 size=700x169
2026-12-01 15:30:48 UTC  CROP  P08 P08_c01.jpg scan_box=1104,220,1188,301 size=700x675
2026-12-01 15:30:48 UTC  CROP  P09 P09_c01.jpg scan_box=1219,237,1625,334 size=700x167
2026-12-01 15:30:49 UTC  CROP  P11 P11_c01.jpg scan_box=1311,310,1644,409 size=700x208
2026-12-01 15:30:49 UTC  CROP  P12 P12_c01.jpg scan_box=391,410,478,483 size=700x587
2026-12-01 15:30:49 UTC  CROP  P13 P13_c01.jpg scan_box=712,510,802,579 size=700x537
2026-12-01 15:30:49 UTC  CROP  P17 P17_c01.jpg scan_box=638,794,1087,878 size=700x131
2026-12-01 15:30:49 UTC  CROP  P17 P17_c02.jpg scan_box=1074,792,1424,883 size=700x182
2026-12-01 15:30:49 UTC  CROP  P18 P18_c01.jpg scan_box=339,938,559,1015 size=700x245
2026-12-01 15:30:49 UTC  CROP  P18 P18_c02.jpg scan_box=581,943,865,1044 size=700x249
2026-12-01 15:30:49 UTC  CROP  P21 P21_c01.jpg scan_box=419,1338,751,1418 size=700x169
2026-12-01 15:30:49 UTC  CROP  P23 P23_c01.jpg scan_box=443,1510,787,1593 size=700x169
2026-12-01 15:30:49 UTC  CROP  P25 P25_c01.jpg scan_box=457,1615,857,1706 size=700x159
2026-12-01 15:30:49 UTC  CROP  P26 P26_c01.jpg scan_box=268,1918,395,1996 size=700x430
2026-12-01 15:30:49 UTC  CROP  P26 P26_c02.jpg scan_box=663,1909,928,1976 size=700x177
2026-12-01 15:30:49 UTC  CROP  P29 P29_c01.jpg scan_box=279,2097,616,2170 size=700x152
2026-12-01 15:30:49 UTC  CROP  P30 P30_c01.jpg scan_box=753,2078,925,2176 size=700x399
2026-12-01 15:30:49 UTC  CROP  P32 P32_c01.jpg scan_box=258,2203,353,2282 size=700x582
2026-12-01 15:30:50 UTC  CROP  P32 P32_c02.jpg scan_box=628,2199,977,2296 size=700x195
2026-12-01 15:30:50 UTC  CROP  P21 P21_c02.jpg scan_box=543,1105,903,1273 size=700x327 on=page.jpg
2026-12-01 15:31:24 UTC  CROP  P04 P04_c02.jpg scan_box=715,14,1244,161 size=700x195
2026-12-01 15:31:24 UTC  CROP  P04 P04_c03.jpg scan_box=964,15,1080,131 size=700x700
2026-12-01 15:31:24 UTC  CROP  P05 P05_c02.jpg scan_box=1317,22,1658,145 size=700x252
2026-12-01 15:31:24 UTC  CROP  P06 P06_c02.jpg scan_box=417,112,1170,215 size=700x96
2026-12-01 15:31:24 UTC  CROP  P25 P25_c02.jpg scan_box=353,1599,975,1703 size=700x117
2026-12-01 15:31:24 UTC  CROP  P21 P21_c03.jpg scan_box=253,1329,742,1414 size=700x122
2026-12-01 15:31:24 UTC  CROP  P23 P23_c02.jpg scan_box=257,1501,778,1602 size=700x136
2026-12-01 15:31:56 UTC  READINGS  places=19 letters=34 seen_sha256=fac1aea7fa791a28bc28c55006c5204767644e52f030258c1e8e080b33f54ebd
2026-12-01 15:32:28 UTC  CROP  P04 P04_c04.jpg scan_box=974,40,1065,154 size=559x700
2026-12-01 15:32:28 UTC  CROP  P05 P05_c03.jpg scan_box=1415,72,1529,145 size=700x448
2026-12-01 15:32:28 UTC  CROP  P06 P06_c03.jpg scan_box=772,131,1015,214 size=700x239
2026-12-01 15:32:28 UTC  CROP  P09 P09_c02.jpg scan_box=1223,244,1623,344 size=700x175
2026-12-01 15:32:28 UTC  CROP  P17 P17_c03.jpg scan_box=874,797,1067,879 size=700x297
2026-12-01 15:32:28 UTC  CROP  P17 P17_c04.jpg scan_box=1170,788,1430,885 size=700x261
2026-12-01 15:32:28 UTC  CROP  P21 P21_c04.jpg scan_box=553,1349,750,1415 size=700x235
2026-12-01 15:32:28 UTC  CROP  P23 P23_c03.jpg scan_box=578,1507,779,1593 size=700x300
2026-12-01 15:32:28 UTC  CROP  P25 P25_c03.jpg scan_box=409,1603,1033,1707 size=700x117
2026-12-01 15:32:29 UTC  CROP  P29 P29_c02.jpg scan_box=279,2086,616,2181 size=700x197
2026-12-01 15:32:29 UTC  CROP  P29 P29_c03.jpg scan_box=1142,1349,1630,1517 size=700x241 on=page.jpg
2026-12-01 15:32:55 UTC  CROP  P25 P25_c04.jpg scan_box=851,1622,981,1700 size=700x420
2026-12-01 15:32:55 UTC  CROP  P25 P25_c05.jpg scan_box=457,1621,856,1702 size=700x142
2026-12-01 15:32:55 UTC  CROP  P04 P04_c05.jpg scan_box=960,30,1099,155 size=700x629
2026-12-01 15:32:55 UTC  CROP  P17 P17_c05.jpg scan_box=638,794,1018,879 size=700x157
2026-12-01 15:32:55 UTC  CROP  P29 P29_c04.jpg scan_box=279,1990,1365,2096 size=700x68
2026-12-01 15:34:36 UTC  APPLY  places=19 changed=6 page_sha256=2138aeaf47d6876250510fc2bcb6d5f2644cc1e95db54102ba4c7ecdfada0ac1 answers_sha256=4b20f7c971f375ef5f6be6486bb63360e5db46b328800b3cbe696a557e268a61 unknown_commands=0
2026-12-01 15:34:37 UTC  DONE  all conditions hold
2026-12-01 15:48:20 UTC  DONE  all conditions hold
```
