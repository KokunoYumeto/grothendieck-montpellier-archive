# How the run worked: P79_30_79_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_30_79_268

Page: cote 79, scan 268. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 6 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:35:55 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=33
2026-12-01 18:37:16 UTC  CROP  P01 P01_c01.jpg scan_box=548,262,789,435 size=700x502
2026-12-01 18:37:18 UTC  CROP  P01 P01_c02.jpg scan_box=1093,123,1280,213 size=700x337
2026-12-01 18:37:19 UTC  CROP  P01 P01_c03.jpg scan_box=1228,213,1584,291 size=700x153
2026-12-01 18:37:21 UTC  CROP  P02 P02_c01.jpg scan_box=290,373,742,475 size=700x158
2026-12-01 18:37:22 UTC  CROP  P03 P03_c01.jpg scan_box=854,398,1158,469 size=700x163
2026-12-01 18:37:24 UTC  CROP  P04 P04_c01.jpg scan_box=356,500,721,594 size=700x180
2026-12-01 18:37:25 UTC  CROP  P05 P05_c01.jpg scan_box=928,566,1166,647 size=700x238
2026-12-01 18:37:26 UTC  CROP  P06 P06_c01.jpg scan_box=341,695,561,792 size=700x309
2026-12-01 18:37:27 UTC  CROP  P13 P13_c01.jpg scan_box=429,1014,727,1103 size=700x209
2026-12-01 18:37:28 UTC  CROP  P14 P14_c01.jpg scan_box=851,1125,1031,1196 size=700x276
2026-12-01 18:37:29 UTC  CROP  P14 P14_c02.jpg scan_box=307,1119,473,1267 size=700x624
2026-12-01 18:37:30 UTC  CROP  P16 P16_c01.jpg scan_box=350,1502,841,1623 size=700x173
2026-12-01 18:37:31 UTC  CROP  P17 P17_c01.jpg scan_box=1049,1451,1380,1562 size=700x235
2026-12-01 18:37:32 UTC  CROP  P18 P18_c01.jpg scan_box=1044,1571,1309,1651 size=700x211
2026-12-01 18:37:34 UTC  CROP  P19 P19_c01.jpg scan_box=1500,1521,1612,1610 size=700x556
2026-12-01 18:37:34 UTC  CROP  P21 P21_c01.jpg scan_box=1052,1745,1234,1834 size=700x342
2026-12-01 18:37:34 UTC  CROP  P22 P22_c01.jpg scan_box=403,1798,663,1879 size=700x218
2026-12-01 18:37:35 UTC  CROP  P23 P23_c01.jpg scan_box=829,1748,1045,1851 size=700x334
2026-12-01 18:37:35 UTC  CROP  P23 P23_c02.jpg scan_box=1450,1731,1656,1833 size=700x347
2026-12-01 18:37:35 UTC  CROP  P24 P24_c01.jpg scan_box=1154,1845,1401,1935 size=700x255
2026-12-01 18:37:36 UTC  CROP  P25 P25_c01.jpg scan_box=391,2017,1351,2119 size=700x74
2026-12-01 18:37:36 UTC  CROP  P28 P28_c01.jpg scan_box=967,2054,1102,2138 size=700x436 on=G04
2026-12-01 18:37:37 UTC  CROP  P29 P29_c01.jpg scan_box=1094,2043,1194,2135 size=700x644 on=G04
2026-12-01 18:37:37 UTC  CROP  P30 P30_c01.jpg scan_box=685,2139,924,2204 size=700x190
2026-12-01 18:37:38 UTC  CROP  P31 P31_c01.jpg scan_box=1190,2130,1274,2199 size=700x575
2026-12-01 18:37:39 UTC  CROP  P33 P33_c01.jpg scan_box=681,2249,1245,2327 size=700x97
2026-12-01 18:37:40 UTC  CROP  P34 P34_c01.jpg scan_box=11,259,431,695 size=674x700 on=page.jpg
2026-12-01 18:38:38 UTC  CROP  P21 P21_c02.jpg scan_box=993,1694,1153,1766 size=700x315
2026-12-01 18:38:38 UTC  CROP  P15 P15_c01.jpg scan_box=346,1378,410,1470 size=487x700
2026-12-01 18:39:52 UTC  READINGS  places=25 letters=50 seen_sha256=47f9c933fbbcce19279de906eed6ad70a4f46806a8a7efe9c28cfd9b94818bd7
2026-12-01 18:44:10 UTC  APPLY  places=25 changed=10 page_sha256=80a8b6d1254b1fac5143e7bce07a7e60180d204c37993d1a876d811cee8ba452 answers_sha256=266a1a7ca7bebc78953a70a8d62dbaf05b1469361d66da8b90372f748e341066 unknown_commands=0
2026-12-01 18:44:11 UTC  DONE  all conditions hold
```
