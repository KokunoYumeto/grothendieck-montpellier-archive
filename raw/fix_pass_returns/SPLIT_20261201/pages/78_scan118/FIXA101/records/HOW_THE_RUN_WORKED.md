# How the run worked: FIXA101_78_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA101_78_118

Page: cote 78, scan 118. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:11:38 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=18
2026-12-01 15:12:02 UTC  CROP  P02 P02_c01.jpg scan_box=215,176,359,254 size=700x379
2026-12-01 15:12:02 UTC  CROP  P03 P03_c01.jpg scan_box=585,171,800,262 size=700x296
2026-12-01 15:12:02 UTC  CROP  P04 P04_c01.jpg scan_box=863,167,1092,266 size=700x303
2026-12-01 15:12:02 UTC  CROP  P06 P06_c01.jpg scan_box=510,268,732,366 size=700x309
2026-12-01 15:12:02 UTC  CROP  P06 P06_c02.jpg scan_box=822,258,1141,371 size=700x248
2026-12-01 15:12:02 UTC  CROP  P06 P06_c03.jpg scan_box=1236,307,1455,377 size=700x224
2026-12-01 15:12:02 UTC  CROP  P07 P07_c01.jpg scan_box=674,410,911,496 size=700x254
2026-12-01 15:12:03 UTC  CROP  P08 P08_c01.jpg scan_box=1088,408,1296,485 size=700x259
2026-12-01 15:12:03 UTC  CROP  P09 P09_c01.jpg scan_box=217,509,444,594 size=700x262
2026-12-01 15:12:03 UTC  CROP  P10 P10_c01.jpg scan_box=1358,501,1613,591 size=700x247
2026-12-01 15:12:03 UTC  CROP  P11 P11_c01.jpg scan_box=1453,592,1656,686 size=700x324
2026-12-01 15:12:03 UTC  CROP  P12 P12_c01.jpg scan_box=400,710,584,799 size=700x339
2026-12-01 15:12:03 UTC  CROP  P13 P13_c01.jpg scan_box=663,691,1174,792 size=700x138
2026-12-01 15:12:03 UTC  CROP  P14 P14_c01.jpg scan_box=200,821,525,912 size=700x196
2026-12-01 15:12:03 UTC  CROP  P15 P15_c01.jpg scan_box=685,810,984,894 size=700x197
2026-12-01 15:12:03 UTC  CROP  P16 P16_c01.jpg scan_box=542,1001,972,1119 size=700x192
2026-12-01 15:12:03 UTC  CROP  P16 P16_c02.jpg scan_box=1004,964,1314,1100 size=700x307
2026-12-01 15:12:03 UTC  CROP  P18 P18_c01.jpg scan_box=403,1168,636,1357 size=700x568
2026-12-01 15:12:03 UTC  CROP  P18 P18_c02.jpg scan_box=583,1222,1080,1332 size=700x155
2026-12-01 15:12:03 UTC  CROP  P18 P18_c03.jpg scan_box=1072,1145,1452,1315 size=700x313
2026-12-01 15:12:03 UTC  CROP  P19 P19_c01.jpg scan_box=1415,1213,1596,1329 size=700x449
2026-12-01 15:12:03 UTC  CROP  P20 P20_c01.jpg scan_box=664,1338,1205,1531 size=700x250
2026-12-01 15:12:03 UTC  CROP  P21 P21_c01.jpg scan_box=206,1721,441,1856 size=700x402
2026-12-01 15:12:03 UTC  CROP  P21 P21_c02.jpg scan_box=386,1740,736,1961 size=700x442
2026-12-01 15:12:03 UTC  CROP  P21 P21_c03.jpg scan_box=780,1711,1330,1970 size=700x330
2026-12-01 15:12:04 UTC  CROP  P21 P21_c04.jpg scan_box=1329,1720,1547,1838 size=700x379
2026-12-01 15:12:04 UTC  CROP  P21 P21_c05.jpg scan_box=822,1971,1422,2156 size=700x216
2026-12-01 15:12:04 UTC  CROP  P21 P21_c06.jpg scan_box=1037,2114,1442,2261 size=700x254
2026-12-01 15:12:27 UTC  CROP  P18 P18_c04.jpg scan_box=349,1130,702,1385 size=700x506
2026-12-01 15:12:27 UTC  CROP  P18 P18_c05.jpg scan_box=1048,1113,1359,1339 size=700x509
2026-12-01 15:12:27 UTC  CROP  P21 P21_c07.jpg scan_box=1273,1929,1479,2029 size=700x340
2026-12-01 15:12:27 UTC  CROP  P21 P21_c08.jpg scan_box=420,1909,680,2082 size=700x466
2026-12-01 15:12:27 UTC  CROP  P21 P21_c09.jpg scan_box=789,1830,986,1957 size=700x451
2026-12-01 15:12:27 UTC  CROP  P21 P21_c10.jpg scan_box=867,2047,1159,2151 size=700x249
2026-12-01 15:13:01 UTC  READINGS  places=18 letters=24 seen_sha256=27ec5f0a0582ac0eddde093338a63503a793289b8daf0536077ae4c1fd5a26d3
2026-12-01 15:13:25 UTC  CROP  P19 P19_c02.jpg scan_box=196,1366,324,1491 size=700x684
2026-12-01 15:13:25 UTC  CROP  P18 P18_c06.jpg scan_box=576,1220,1023,1318 size=700x153
2026-12-01 15:13:26 UTC  CROP  P21 P21_c11.jpg scan_box=1183,1700,1285,1777 size=700x528
2026-12-01 15:13:26 UTC  CROP  P21 P21_c12.jpg scan_box=1336,1944,1442,2008 size=700x423
2026-12-01 15:14:31 UTC  APPLY  places=18 changed=4 page_sha256=34734680b3612d6f5688fd5a8884d73bbe1caea440471f74e06402405cfe94f2 answers_sha256=2ea37a081c73c041a97308e640b8f6fda075c10c0c5e242b6120923a7b3bdd7f unknown_commands=0
2026-12-01 15:14:31 UTC  DONE  all conditions hold
2026-12-01 15:43:57 UTC  DONE  all conditions hold
```
