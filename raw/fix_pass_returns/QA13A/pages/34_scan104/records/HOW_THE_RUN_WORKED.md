# How the run worked: QA13A_34_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_104

Page: cote 34, scan 104. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 12:21:34 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=29
2026-12-01 12:22:02 UTC  CROP  P01 P01_c01.jpg scan_box=714,62,1113,125 size=700x111
2026-12-01 12:22:02 UTC  CROP  P01 P01_c02.jpg scan_box=1138,61,1642,127 size=700x92
2026-12-01 12:22:03 UTC  CROP  P02 P02_c01.jpg scan_box=330,116,511,169 size=700x205
2026-12-01 12:22:03 UTC  CROP  P03 P03_c01.jpg scan_box=868,110,945,167 size=700x518
2026-12-01 12:22:03 UTC  CROP  P04 P04_c01.jpg scan_box=1019,151,1109,201 size=700x389
2026-12-01 12:22:03 UTC  CROP  P06 P06_c01.jpg scan_box=1360,274,1661,354 size=700x186
2026-12-01 12:22:14 UTC  CROP  P08 P08_c01.jpg scan_box=694,390,823,452 size=700x336
2026-12-01 12:22:14 UTC  CROP  P10 P10_c01.jpg scan_box=1249,380,1355,451 size=700x469
2026-12-01 12:22:14 UTC  CROP  P13 P13_c01.jpg scan_box=250,766,637,823 size=700x103
2026-12-01 12:22:15 UTC  CROP  P14 P14_c01.jpg scan_box=1252,730,1335,802 size=700x607
2026-12-01 12:22:15 UTC  CROP  P16 P16_c01.jpg scan_box=515,921,788,1027 size=700x272
2026-12-01 12:22:15 UTC  CROP  P16 P16_c02.jpg scan_box=788,914,1060,1019 size=700x270
2026-12-01 12:22:15 UTC  CROP  P16 P16_c03.jpg scan_box=1084,916,1489,1016 size=700x173
2026-12-01 12:22:25 UTC  CROP  P18 P18_c01.jpg scan_box=475,1082,555,1146 size=700x560
2026-12-01 12:22:25 UTC  CROP  P19 P19_c01.jpg scan_box=584,1079,809,1148 size=700x215
2026-12-01 12:22:26 UTC  CROP  P20 P20_c01.jpg scan_box=373,1162,462,1235 size=700x574
2026-12-01 12:22:26 UTC  CROP  P21 P21_c01.jpg scan_box=609,1165,695,1236 size=700x578
2026-12-01 12:22:26 UTC  CROP  P23 P23_c01.jpg scan_box=642,1243,726,1309 size=700x550
2026-12-01 12:22:26 UTC  CROP  P25 P25_c01.jpg scan_box=1412,1291,1497,1366 size=700x618
2026-12-01 12:22:26 UTC  CROP  P26 P26_c01.jpg scan_box=708,1403,836,1469 size=700x361
2026-12-01 12:22:26 UTC  CROP  P28 P28_c01.jpg scan_box=561,1852,645,1918 size=700x550
2026-12-01 12:22:26 UTC  CROP  P29 P29_c01.jpg scan_box=1177,1827,1324,1894 size=700x319
2026-12-01 12:22:41 UTC  CROP  P01 P01_c03.jpg scan_box=217,130,291,169 size=700x369
2026-12-01 12:22:41 UTC  CROP  P05 P05_c01.jpg scan_box=237,313,430,368 size=700x199
2026-12-01 12:22:41 UTC  CROP  P11 P11_c01.jpg scan_box=240,581,534,645 size=700x152
2026-12-01 12:22:41 UTC  CROP  P12 P12_c01.jpg scan_box=1043,576,1364,675 size=700x216
2026-12-01 12:22:41 UTC  CROP  P15 P15_c01.jpg scan_box=244,818,754,874 size=700x77
2026-12-01 12:22:41 UTC  CROP  P24 P24_c01.jpg scan_box=1210,1241,1380,1293 size=700x214
2026-12-01 12:23:07 UTC  READINGS  places=29 letters=49 seen_sha256=0f759bdd7e14bc81e2e2823abb6fdad6530d960c021999af507bd60ec276d60f
2026-12-01 12:23:21 UTC  CROP  P03 P03_c02.jpg scan_box=222,164,668,209 size=700x71
2026-12-01 12:23:21 UTC  CROP  P06 P06_c02.jpg scan_box=1131,294,1353,367 size=700x230
2026-12-01 12:23:21 UTC  CROP  P21 P21_c02.jpg scan_box=1134,1072,1272,1139 size=700x340 on=G03
2026-12-01 12:23:21 UTC  CROP  P24 P24_c02.jpg scan_box=997,1238,1142,1304 size=700x319
2026-12-01 12:23:22 UTC  CROP  P22 P22_c01.jpg scan_box=741,1161,855,1219 size=700x356
2026-12-01 12:24:12 UTC  APPLY  places=29 changed=11 page_sha256=e47678a62b1ad67f30b6c7501a26ffdd73d7a4ce2b2e3ee52e2e3add16f1211b answers_sha256=b9e66c357442fa465345697f62ade1f1b55be834a830199824a125f1b6935cbf unknown_commands=0
2026-12-01 12:24:28 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:49:53 UTC  APPLY  places=29 changed=12 page_sha256=a677b61fb3595f7e5213b152d7111fd87a219ff853613730e879f66a8af50ea5 answers_sha256=be5636e7034e0d239e61235bc2a86b54908a6cecaf4136404064539d5f0b1ed0 unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```
