# How the run worked: Q41_01_41_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_01_41_006

Page: cote 41, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 43 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

43 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 14 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 10 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 31 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 26 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:32 UTC  PLACES  places=43 pictures=7 his=0 placed_by_map=49
2026-12-02 08:33:50 UTC  CROP  P01 P01_c01.jpg scan_box=154,53,409,404 size=509x700
2026-12-02 08:33:50 UTC  CROP  P01 P01_c02.jpg scan_box=540,167,854,270 size=700x230
2026-12-02 08:33:51 UTC  CROP  P04 P04_c01.jpg scan_box=1392,211,1525,324 size=700x595
2026-12-02 08:33:51 UTC  CROP  P05 P05_c01.jpg scan_box=906,364,1240,433 size=700x145
2026-12-02 08:33:51 UTC  CROP  P06 P06_c01.jpg scan_box=912,433,994,493 size=700x512
2026-12-02 08:33:52 UTC  CROP  P08 P08_c01.jpg scan_box=1092,487,1293,558 size=700x247
2026-12-02 08:33:52 UTC  CROP  P09 P09_c01.jpg scan_box=1086,543,1317,636 size=700x282
2026-12-02 08:33:53 UTC  CROP  P10 P10_c01.jpg scan_box=970,637,1111,682 size=700x223
2026-12-02 08:33:53 UTC  CROP  P11 P11_c01.jpg scan_box=1202,630,1386,686 size=700x213
2026-12-02 08:33:53 UTC  CROP  P12 P12_c01.jpg scan_box=1475,623,1650,700 size=700x308
2026-12-02 08:33:54 UTC  CROP  P13 P13_c01.jpg scan_box=746,695,935,743 size=700x178
2026-12-02 08:33:54 UTC  CROP  P14 P14_c01.jpg scan_box=943,686,1168,753 size=700x208
2026-12-02 08:33:55 UTC  CROP  P15 P15_c01.jpg scan_box=1215,687,1282,754 size=700x700
2026-12-02 08:33:55 UTC  CROP  P16 P16_c01.jpg scan_box=973,801,1181,871 size=700x236
2026-12-02 08:33:56 UTC  CROP  P17 P17_c01.jpg scan_box=1228,808,1390,886 size=700x337
2026-12-02 08:33:56 UTC  CROP  P18 P18_c01.jpg scan_box=1396,820,1665,879 size=700x154
2026-12-02 08:33:57 UTC  CROP  P19 P19_c01.jpg scan_box=619,868,873,923 size=700x152
2026-12-02 08:33:57 UTC  CROP  P20 P20_c01.jpg scan_box=1147,869,1360,933 size=700x210
2026-12-02 08:33:58 UTC  CROP  P22 P22_c01.jpg scan_box=393,1096,675,1173 size=700x191
2026-12-02 08:33:58 UTC  CROP  P23 P23_c01.jpg scan_box=936,1086,1066,1176 size=700x485
2026-12-02 08:33:58 UTC  CROP  P24 P24_c01.jpg scan_box=1080,1097,1364,1171 size=700x182
2026-12-02 08:33:59 UTC  CROP  P25 P25_c01.jpg scan_box=1375,1099,1442,1176 size=609x700
2026-12-02 08:33:59 UTC  CROP  P26 P26_c01.jpg scan_box=1493,1101,1659,1180 size=700x333
2026-12-02 08:34:00 UTC  CROP  P27 P27_c01.jpg scan_box=608,1174,683,1264 size=583x700
2026-12-02 08:34:00 UTC  CROP  P28 P28_c01.jpg scan_box=773,1167,875,1245 size=700x535
2026-12-02 08:34:53 UTC  CROP  P29 P29_c01.jpg scan_box=1205,1175,1430,1240 size=700x202
2026-12-02 08:34:53 UTC  CROP  P30 P30_c01.jpg scan_box=1025,1261,1117,1329 size=700x517
2026-12-02 08:34:53 UTC  CROP  P31 P31_c01.jpg scan_box=654,1313,837,1368 size=700x210
2026-12-02 08:34:54 UTC  CROP  P33 P33_c01.jpg scan_box=1099,1295,1653,1369 size=700x94
2026-12-02 08:34:55 UTC  CROP  P36 P36_c01.jpg scan_box=441,1518,567,1586 size=700x378
2026-12-02 08:34:55 UTC  CROP  P37 P37_c01.jpg scan_box=530,1510,775,1581 size=700x203
2026-12-02 08:34:56 UTC  CROP  P38 P38_c01.jpg scan_box=1255,1462,1636,1522 size=700x110
2026-12-02 08:34:56 UTC  CROP  P38 P38_c02.jpg scan_box=263,1568,635,1633 size=700x122
2026-12-02 08:34:57 UTC  CROP  P40 P40_c01.jpg scan_box=1344,1717,1566,1781 size=700x202
2026-12-02 08:34:57 UTC  CROP  P41 P41_c01.jpg scan_box=347,1800,574,1884 size=700x259
2026-12-02 08:34:57 UTC  CROP  P42 P42_c01.jpg scan_box=786,1780,1262,1871 size=700x134
2026-12-02 08:34:58 UTC  CROP  P43 P43_c01.jpg scan_box=1256,1788,1519,1873 size=700x226
2026-12-02 08:34:58 UTC  CROP  P44 P44_c01.jpg scan_box=533,1880,672,1963 size=700x418
2026-12-02 08:34:59 UTC  CROP  P45 P45_c01.jpg scan_box=1033,1881,1136,1946 size=700x442
2026-12-02 08:34:59 UTC  CROP  P46 P46_c01.jpg scan_box=1007,1966,1221,2016 size=700x164
2026-12-02 08:35:00 UTC  CROP  P47 P47_c01.jpg scan_box=794,2013,958,2072 size=700x252
2026-12-02 08:35:00 UTC  CROP  P48 P48_c01.jpg scan_box=1464,2013,1624,2067 size=700x236
2026-12-02 08:35:01 UTC  CROP  P49 P49_c01.jpg scan_box=1016,2061,1259,2127 size=700x190
2026-12-02 08:35:01 UTC  CROP  P50 P50_c01.jpg scan_box=3,552,576,1048 size=700x606
2026-12-02 08:35:02 UTC  CROP  P51 P51_c01.jpg scan_box=53,627,569,1036 size=700x555
2026-12-02 08:36:01 UTC  CROP  P51 P51_c02.jpg scan_box=3,811,576,1093 size=700x345 on=page.jpg
2026-12-02 08:37:44 UTC  READINGS  places=43 letters=85 seen_sha256=aabc2ab6b21b662b14a9df45d7a62e1d2785a5031b5a61c6d1c8d87df097bc93
2026-12-02 08:40:01 UTC  CROP  X01 X01_c01.jpg scan_box=663,622,750,683 size=700x491 on=G02
2026-12-02 08:40:02 UTC  CROP  X02 X02_c01.jpg scan_box=1176,2063,1275,2124 size=700x431 on=G06
2026-12-02 08:41:58 UTC  CROP  X03 X03_c01.jpg scan_box=802,2016,957,2071 size=700x248 on=G06
2026-12-02 08:50:41 UTC  APPLY  places=43 changed=20 page_sha256=97f514df2458740dd55fbab16631865e9f1a62140f03fa34289aa1008a1be46c answers_sha256=64cc32a81f9504b2a26d957f7b82cea62fa8ffefaf96c1f27d5fdd92da04294f unknown_commands=0
2026-12-02 08:50:41 UTC  DONE  all conditions hold
2026-12-02 09:03:55 UTC  DONE  all conditions hold
```
