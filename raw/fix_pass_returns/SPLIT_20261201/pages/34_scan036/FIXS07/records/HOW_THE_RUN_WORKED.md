# How the run worked: FIXS07_34_036

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS07_34_036

Page: cote 34, scan 36. Written by tools/done.py from out/progress.log, 2026-12-01 10:47:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 49 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:41:51 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=0
2026-12-01 10:42:35 UTC  CROP  P01 P01_c01.jpg scan_box=1323,97,1415,162 size=700x495
2026-12-01 10:42:36 UTC  CROP  P02 P02_c01.jpg scan_box=851,134,1226,224 size=700x168
2026-12-01 10:42:36 UTC  CROP  P04 P04_c01.jpg scan_box=545,223,732,323 size=700x374
2026-12-01 10:42:37 UTC  CROP  P05 P05_c01.jpg scan_box=767,312,867,384 size=700x504
2026-12-01 10:42:37 UTC  CROP  P07 P07_c01.jpg scan_box=246,389,516,488 size=700x257
2026-12-01 10:42:38 UTC  CROP  P08 P08_c01.jpg scan_box=1186,416,1264,466 size=700x449
2026-12-01 10:42:40 UTC  CROP  P09 P09_c01.jpg scan_box=553,516,643,579 size=700x490
2026-12-01 10:42:40 UTC  CROP  P10 P10_c01.jpg scan_box=793,477,1117,577 size=700x216
2026-12-01 10:42:40 UTC  CROP  P10 P10_c02.jpg scan_box=1117,476,1567,585 size=700x170
2026-12-01 10:42:41 UTC  CROP  P10 P10_c03.jpg scan_box=159,569,783,661 size=700x103 on=page.jpg
2026-12-01 10:42:41 UTC  CROP  P10 P10_c04.jpg scan_box=744,562,1304,649 size=700x109 on=page.jpg
2026-12-01 10:42:41 UTC  CROP  P10 P10_c05.jpg scan_box=1246,554,1653,661 size=700x184 on=page.jpg
2026-12-01 10:42:41 UTC  CROP  P10 P10_c06.jpg scan_box=171,641,810,733 size=700x101 on=page.jpg
2026-12-01 10:42:41 UTC  CROP  P10 P10_c07.jpg scan_box=771,634,1406,744 size=700x121 on=page.jpg
2026-12-01 10:42:42 UTC  CROP  P11 P11_c01.jpg scan_box=450,860,913,955 size=700x144
2026-12-01 10:42:42 UTC  CROP  P12 P12_c01.jpg scan_box=1236,871,1582,986 size=700x233
2026-12-01 10:42:42 UTC  CROP  P13 P13_c01.jpg scan_box=1289,920,1601,1014 size=700x211
2026-12-01 10:42:42 UTC  CROP  P14 P14_c01.jpg scan_box=391,1088,555,1162 size=700x316
2026-12-01 10:43:08 UTC  CROP  P10 P10_c08.jpg scan_box=1330,630,1642,725 size=700x213 on=page.jpg
2026-12-01 10:43:10 UTC  CROP  P11 P11_c02.jpg scan_box=909,847,1119,932 size=700x283
2026-12-01 10:43:10 UTC  CROP  P13 P13_c02.jpg scan_box=1429,931,1623,1010 size=700x285
2026-12-01 10:43:10 UTC  CROP  P15 P15_c01.jpg scan_box=549,1064,840,1164 size=700x241
2026-12-01 10:43:11 UTC  CROP  P16 P16_c01.jpg scan_box=168,1149,332,1214 size=700x277
2026-12-01 10:43:11 UTC  CROP  P17 P17_c01.jpg scan_box=633,1155,823,1213 size=700x214
2026-12-01 10:43:11 UTC  CROP  P18 P18_c01.jpg scan_box=1031,1127,1267,1237 size=700x326
2026-12-01 10:43:12 UTC  CROP  P19 P19_c01.jpg scan_box=1448,1130,1647,1208 size=700x274
2026-12-01 10:43:12 UTC  CROP  P20 P20_c01.jpg scan_box=745,1228,836,1322 size=678x700
2026-12-01 10:43:12 UTC  CROP  P21 P21_c01.jpg scan_box=1192,1207,1337,1282 size=700x362
2026-12-01 10:43:12 UTC  CROP  P22 P22_c01.jpg scan_box=1501,1306,1605,1383 size=700x518
2026-12-01 10:43:13 UTC  CROP  P23 P23_c01.jpg scan_box=1031,1419,1256,1497 size=700x243
2026-12-01 10:43:13 UTC  CROP  P24 P24_c01.jpg scan_box=1462,1425,1634,1505 size=700x326
2026-12-01 10:43:16 UTC  CROP  P24 P24_c02.jpg scan_box=230,1538,625,1600 size=700x110
2026-12-01 10:43:16 UTC  CROP  P24 P24_c03.jpg scan_box=634,1536,1043,1637 size=700x173
2026-12-01 10:43:16 UTC  CROP  P25 P25_c01.jpg scan_box=0,470,205,665 size=700x666 on=page.jpg
2026-12-01 10:43:17 UTC  CROP  P25 P25_c02.jpg scan_box=0,630,205,824 size=700x662 on=page.jpg
2026-12-01 10:43:17 UTC  CROP  P25 P25_c03.jpg scan_box=0,809,217,1014 size=700x661 on=page.jpg
2026-12-01 10:43:17 UTC  CROP  P25 P25_c04.jpg scan_box=0,968,198,1166 size=700x700 on=page.jpg
2026-12-01 10:43:18 UTC  CROP  P25 P25_c05.jpg scan_box=0,1139,213,1341 size=700x664 on=page.jpg
2026-12-01 10:43:18 UTC  CROP  P25 P25_c06.jpg scan_box=0,1306,220,1466 size=700x509 on=page.jpg
2026-12-01 10:43:45 UTC  CROP  P03 P03_c01.jpg scan_box=226,240,321,325 size=700x626
2026-12-01 10:43:45 UTC  CROP  P06 P06_c01.jpg scan_box=896,324,1078,381 size=700x219
2026-12-01 10:43:45 UTC  CROP  P16 P16_c02.jpg scan_box=203,1198,336,1267 size=700x363
2026-12-01 10:43:46 UTC  CROP  P17 P17_c02.jpg scan_box=633,1171,809,1258 size=700x346
2026-12-01 10:43:46 UTC  CROP  P20 P20_c02.jpg scan_box=734,1248,826,1349 size=638x700
2026-12-01 10:43:46 UTC  CROP  P21 P21_c02.jpg scan_box=1192,1221,1337,1307 size=700x415
2026-12-01 10:43:46 UTC  CROP  P25 P25_c07.jpg scan_box=60,444,300,661 size=700x633 on=page.jpg
2026-12-01 10:43:47 UTC  CROP  P25 P25_c08.jpg scan_box=53,569,296,771 size=700x582 on=page.jpg
2026-12-01 10:43:47 UTC  CROP  P25 P25_c09.jpg scan_box=72,714,300,889 size=700x537 on=page.jpg
2026-12-01 10:43:47 UTC  CROP  P25 P25_c10.jpg scan_box=98,862,334,1022 size=700x475 on=page.jpg
2026-12-01 10:44:34 UTC  READINGS  places=25 letters=44 seen_sha256=908157f072c2d4139df536cfd9582f5a70f7aeb14bbb73660c59d2426b09545f
2026-12-01 10:45:04 UTC  CROP  P11 P11_c03.jpg scan_box=1025,801,1153,929 size=700x700
2026-12-01 10:45:05 UTC  CROP  P13 P13_c03.jpg scan_box=1433,947,1521,1000 size=700x422
2026-12-01 10:45:05 UTC  CROP  P24 P24_c04.jpg scan_box=246,1598,745,1692 size=700x132
2026-12-01 10:45:08 UTC  CROP  P10 P10_c09.jpg scan_box=1362,527,1572,593 size=700x220
2026-12-01 10:47:01 UTC  APPLY  places=25 changed=8 page_sha256=ee491e9ae19ffc1548bb75c7c9a90d9874992bb67c44ae1e5c150f036413555d answers_sha256=b2bf5ec6d278b4a2c4bc7f5121ca1be034342e10026247aceeba2a144a73160b unknown_commands=0
2026-12-01 10:47:01 UTC  DONE  all conditions hold
```
