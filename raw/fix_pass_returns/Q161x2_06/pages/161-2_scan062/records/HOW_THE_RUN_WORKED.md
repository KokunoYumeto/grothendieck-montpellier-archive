# How the run worked: Q161x2_06_161-2_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_06_161-2_062

Page: cote 161-2, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 14 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 11 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 22 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:14 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=39
2026-12-02 08:46:46 UTC  CROP  P04 P04_c01.jpg scan_box=688,177,1101,266 size=700x151
2026-12-02 08:46:47 UTC  CROP  P05 P05_c01.jpg scan_box=745,264,953,316 size=700x175
2026-12-02 08:46:47 UTC  CROP  P06 P06_c01.jpg scan_box=1112,258,1340,323 size=700x200
2026-12-02 08:46:47 UTC  CROP  P07 P07_c01.jpg scan_box=925,321,1035,375 size=700x344
2026-12-02 08:46:47 UTC  CROP  P08 P08_c01.jpg scan_box=1118,313,1485,416 size=700x196
2026-12-02 08:46:47 UTC  CROP  P09 P09_c01.jpg scan_box=599,338,1138,409 size=700x92
2026-12-02 08:46:47 UTC  CROP  P09 P09_c02.jpg scan_box=1129,383,1715,466 size=700x99
2026-12-02 08:46:47 UTC  CROP  P11 P11_c01.jpg scan_box=280,433,870,512 size=700x94
2026-12-02 08:46:48 UTC  CROP  P12 P12_c01.jpg scan_box=276,529,561,585 size=700x138
2026-12-02 08:46:48 UTC  CROP  P13 P13_c01.jpg scan_box=636,601,874,686 size=700x250
2026-12-02 08:46:48 UTC  CROP  P13 P13_c02.jpg scan_box=1027,582,1355,720 size=700x295
2026-12-02 08:46:48 UTC  CROP  P14 P14_c01.jpg scan_box=894,700,1420,777 size=700x102
2026-12-02 08:46:48 UTC  CROP  P15 P15_c01.jpg scan_box=282,776,635,893 size=700x232
2026-12-02 08:46:48 UTC  CROP  P16 P16_c01.jpg scan_box=1062,769,1170,863 size=700x609
2026-12-02 08:46:48 UTC  CROP  P17 P17_c01.jpg scan_box=1531,787,1595,843 size=700x612
2026-12-02 08:46:49 UTC  CROP  P18 P18_c01.jpg scan_box=952,852,1053,942 size=700x624
2026-12-02 08:46:49 UTC  CROP  P19 P19_c01.jpg scan_box=1510,854,1714,920 size=700x226
2026-12-02 08:46:49 UTC  CROP  P21 P21_c01.jpg scan_box=1082,1012,1203,1075 size=700x364
2026-12-02 08:46:49 UTC  CROP  P22 P22_c01.jpg scan_box=1192,1006,1577,1078 size=700x131
2026-12-02 08:46:49 UTC  CROP  P23 P23_c01.jpg scan_box=204,1059,398,1131 size=700x260
2026-12-02 08:46:49 UTC  CROP  P25 P25_c01.jpg scan_box=461,1116,884,1184 size=700x113
2026-12-02 08:46:50 UTC  CROP  P26 P26_c01.jpg scan_box=879,1049,1705,1171 size=700x103
2026-12-02 08:46:50 UTC  CROP  P27 P27_c01.jpg scan_box=274,1109,936,1240 size=700x139
2026-12-02 08:46:50 UTC  CROP  P27 P27_c02.jpg scan_box=267,1319,1230,1463 size=700x105
2026-12-02 08:46:50 UTC  CROP  P28 P28_c01.jpg scan_box=353,1460,524,1532 size=700x295
2026-12-02 08:46:50 UTC  CROP  P29 P29_c01.jpg scan_box=634,1454,780,1522 size=700x326
2026-12-02 08:46:50 UTC  CROP  P30 P30_c01.jpg scan_box=779,1582,1319,1662 size=700x104
2026-12-02 08:46:51 UTC  CROP  P31 P31_c01.jpg scan_box=573,1655,762,1714 size=700x219
2026-12-02 08:46:51 UTC  CROP  P32 P32_c01.jpg scan_box=1127,1630,1223,1714 size=700x612
2026-12-02 08:46:51 UTC  CROP  P33 P33_c01.jpg scan_box=294,1731,496,1829 size=700x340
2026-12-02 08:46:51 UTC  CROP  P35 P35_c01.jpg scan_box=1580,1727,1689,1798 size=700x456
2026-12-02 08:46:51 UTC  CROP  P36 P36_c01.jpg scan_box=930,1859,1279,1930 size=700x142
2026-12-02 08:46:52 UTC  CROP  P38 P38_c01.jpg scan_box=857,1932,1184,2007 size=700x161
2026-12-02 08:46:52 UTC  CROP  P39 P39_c01.jpg scan_box=627,2051,785,2112 size=700x270
2026-12-02 08:48:19 UTC  READINGS  places=33 letters=63 seen_sha256=618c51e17c1ab8d3eb10afd397d7657ec54246fd6413525c9129ddaf7d043c79
2026-12-02 08:50:04 UTC  CROP  P27 P27_c03.jpg scan_box=521,1127,1028,1199 size=700x99
2026-12-02 08:50:04 UTC  CROP  P27 P27_c04.jpg scan_box=1088,1248,1441,1315 size=700x133
2026-12-02 08:56:31 UTC  APPLY  places=33 changed=9 page_sha256=c06291fa66f4d7fac461e2b12aff8bfb9167d9dbf710cd212b6299929f5b4961 answers_sha256=f767f4feb573b0f43602682862ec3a0947f865c20a3ff1fd7ff3dce2fb7aa3d7 unknown_commands=0
2026-12-02 08:56:31 UTC  DONE  all conditions hold
2026-12-02 08:56:35 UTC  DONE  all conditions hold
2026-12-02 08:59:43 UTC  APPLY  places=33 changed=9 page_sha256=c06291fa66f4d7fac461e2b12aff8bfb9167d9dbf710cd212b6299929f5b4961 answers_sha256=2e0b76fc6a7eefbf934555b2836a3f2af5f2bb7a9bc4cb925f224bf93708f730 unknown_commands=0
2026-12-02 08:59:43 UTC  DONE  all conditions hold
2026-12-02 08:59:51 UTC  DONE  all conditions hold
```
