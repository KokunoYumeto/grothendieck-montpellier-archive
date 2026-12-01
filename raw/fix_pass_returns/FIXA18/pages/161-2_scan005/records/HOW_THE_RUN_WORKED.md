# How the run worked: FIXA18_161-2_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA18_161-2_005

Page: cote 161-2, scan 5. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:50:51 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=27
2026-12-01 10:51:31 UTC  CROP  P01 P01_c01.jpg scan_box=1159,205,1239,247 size=700x368
2026-12-01 10:51:31 UTC  CROP  P03 P03_c01.jpg scan_box=330,264,619,319 size=700x133
2026-12-01 10:51:32 UTC  CROP  P04 P04_c01.jpg scan_box=728,256,1053,323 size=700x144
2026-12-01 10:51:32 UTC  CROP  P05 P05_c01.jpg scan_box=1217,410,1639,467 size=700x95
2026-12-01 10:51:32 UTC  CROP  P05 P05_c02.jpg scan_box=613,401,733,456 size=700x321
2026-12-01 10:51:33 UTC  CROP  P06 P06_c01.jpg scan_box=298,644,339,681 size=700x632
2026-12-01 10:51:33 UTC  CROP  P08 P08_c01.jpg scan_box=716,651,762,687 size=700x548
2026-12-01 10:51:34 UTC  CROP  P09 P09_c01.jpg scan_box=948,645,1014,688 size=700x456
2026-12-01 10:51:34 UTC  CROP  P10 P10_c01.jpg scan_box=1320,641,1380,687 size=700x537
2026-12-01 10:51:34 UTC  CROP  P11 P11_c01.jpg scan_box=614,719,1108,778 size=700x84 on=G02
2026-12-01 10:51:35 UTC  CROP  P12 P12_c01.jpg scan_box=1513,884,1695,977 size=700x358
2026-12-01 10:51:35 UTC  CROP  P13 P13_c01.jpg scan_box=347,997,1099,1060 size=700x59
2026-12-01 10:51:36 UTC  CROP  P13 P13_c02.jpg scan_box=1043,1005,1682,1062 size=700x62
2026-12-01 10:51:51 UTC  CROP  P14 P14_c01.jpg scan_box=1081,1096,1295,1162 size=700x216
2026-12-01 10:51:51 UTC  CROP  P15 P15_c01.jpg scan_box=558,1171,935,1253 size=700x152
2026-12-01 10:51:51 UTC  CROP  P17 P17_c01.jpg scan_box=724,1247,1018,1336 size=700x212
2026-12-01 10:51:52 UTC  CROP  P21 P21_c01.jpg scan_box=552,1586,963,1680 size=700x160
2026-12-01 10:51:52 UTC  CROP  P21 P21_c02.jpg scan_box=1344,1590,1567,1647 size=700x179
2026-12-01 10:51:53 UTC  CROP  P22 P22_c01.jpg scan_box=1317,1643,1450,1689 size=700x242
2026-12-01 10:51:53 UTC  CROP  P23 P23_c01.jpg scan_box=440,1749,721,1818 size=700x172
2026-12-01 10:51:53 UTC  CROP  P23 P23_c02.jpg scan_box=744,1758,1165,1883 size=700x208
2026-12-01 10:51:54 UTC  CROP  P25 P25_c01.jpg scan_box=781,1981,1291,2091 size=700x151
2026-12-01 10:51:54 UTC  CROP  P26 P26_c01.jpg scan_box=1151,2106,1310,2158 size=700x229
2026-12-01 10:51:55 UTC  CROP  P27 P27_c01.jpg scan_box=1573,2097,1676,2157 size=700x408
2026-12-01 10:51:55 UTC  CROP  P28 P28_c01.jpg scan_box=51,1089,232,1931 size=150x700 on=page.jpg
2026-12-01 10:51:55 UTC  CROP  P29 P29_c01.jpg scan_box=86,342,220,1121 size=120x700 on=page.jpg
2026-12-01 10:52:16 UTC  CROP  P28 P28_c02.jpg scan_box=39,755,126,1400 size=94x700 on=page.jpg
2026-12-01 10:52:17 UTC  CROP  P29 P29_c02.jpg scan_box=31,2139,98,2222 size=565x700 on=page.jpg
2026-12-01 10:52:17 UTC  CROP  P01 P01_c02.jpg scan_box=721,189,910,248 size=700x219
2026-12-01 10:52:17 UTC  CROP  P05 P05_c03.jpg scan_box=510,472,926,549 size=700x130
2026-12-01 10:52:18 UTC  CROP  P13 P13_c03.jpg scan_box=346,1043,1656,1095 size=700x28
2026-12-01 10:52:18 UTC  CROP  P17 P17_c02.jpg scan_box=530,1519,577,1608 size=370x700 on=G04
2026-12-01 10:52:18 UTC  CROP  P19 P19_c01.jpg scan_box=291,1449,1300,1524 size=700x52
2026-12-01 10:52:19 UTC  CROP  P25 P25_c02.jpg scan_box=1288,1998,1611,2083 size=700x184
2026-12-01 10:52:34 UTC  CROP  P28 P28_c03.jpg scan_box=66,1282,244,1888 size=206x700 on=page.jpg
2026-12-01 10:52:34 UTC  CROP  P28 P28_c04.jpg scan_box=86,932,244,1436 size=219x700 on=page.jpg
2026-12-01 10:52:34 UTC  CROP  P29 P29_c03.jpg scan_box=110,586,228,1038 size=183x700 on=page.jpg
2026-12-01 10:52:35 UTC  CROP  P29 P29_c04.jpg scan_box=114,318,228,590 size=293x700 on=page.jpg
2026-12-01 10:52:35 UTC  CROP  P18 P18_c01.jpg scan_box=268,1349,365,1427 size=700x563
2026-12-01 10:52:36 UTC  CROP  P20 P20_c01.jpg scan_box=446,1533,607,1592 size=700x257
2026-12-01 10:52:36 UTC  CROP  P24 P24_c01.jpg scan_box=355,1888,507,1945 size=700x262
2026-12-01 10:53:30 UTC  READINGS  places=29 letters=51 seen_sha256=a6f1e70e4a5c905474173d5d2a8c8f065f0e9f43e19098f95a911505b7225b1b
2026-12-01 10:53:45 UTC  CROP  P01 P01_c03.jpg scan_box=876,205,948,249 size=700x428
2026-12-01 10:53:46 UTC  CROP  P02 P02_c01.jpg scan_box=1148,199,1257,258 size=700x379
2026-12-01 10:53:46 UTC  CROP  P26 P26_c02.jpg scan_box=1213,2116,1260,2148 size=700x477
2026-12-01 10:53:47 UTC  CROP  P05 P05_c04.jpg scan_box=1054,337,1247,403 size=700x239
2026-12-01 10:53:47 UTC  CROP  P20 P20_c02.jpg scan_box=517,1567,1249,1603 size=700x34 on=G04
2026-12-01 10:54:37 UTC  APPLY  places=29 changed=9 page_sha256=b59365216058927fb450caa986188ff52666e36d10d4df40d3ec206e590c8137 answers_sha256=b4cab81af0fe2171379d103ae567ab706504dec159941970fd20e848fd311922 unknown_commands=0
2026-12-01 10:54:39 UTC  DONE  all conditions hold
2026-12-01 11:34:26 UTC  DONE  all conditions hold
2026-12-01 11:35:14 UTC  DONE  all conditions hold
```
