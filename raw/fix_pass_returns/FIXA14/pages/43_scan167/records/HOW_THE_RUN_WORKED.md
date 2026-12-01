# How the run worked: FIXA14_43_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_167

Page: cote 43, scan 167. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:45:37 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=21
2026-12-01 10:46:15 UTC  CROP  P01 P01_c01.jpg scan_box=732,64,891,130 size=700x291
2026-12-01 10:46:16 UTC  CROP  P02 P02_c01.jpg scan_box=1417,32,1654,157 size=700x369
2026-12-01 10:46:16 UTC  CROP  P03 P03_c01.jpg scan_box=732,144,1031,270 size=700x295
2026-12-01 10:46:16 UTC  CROP  P03 P03_c02.jpg scan_box=971,133,1199,234 size=700x310
2026-12-01 10:46:17 UTC  CROP  P03 P03_c03.jpg scan_box=1181,119,1350,233 size=700x472
2026-12-01 10:46:17 UTC  CROP  P06 P06_c01.jpg scan_box=542,531,697,643 size=700x506
2026-12-01 10:46:17 UTC  CROP  P06 P06_c02.jpg scan_box=846,530,1053,599 size=700x233
2026-12-01 10:46:18 UTC  CROP  P06 P06_c03.jpg scan_box=1124,530,1270,617 size=700x417
2026-12-01 10:46:18 UTC  CROP  P06 P06_c04.jpg scan_box=992,612,1349,767 size=700x304
2026-12-01 10:46:19 UTC  CROP  P07 P07_c01.jpg scan_box=710,764,802,889 size=515x700
2026-12-01 10:46:19 UTC  CROP  P08 P08_c01.jpg scan_box=716,780,1025,886 size=700x240
2026-12-01 10:46:19 UTC  CROP  P09 P09_c01.jpg scan_box=1268,801,1639,883 size=700x155
2026-12-01 10:46:39 UTC  CROP  P10 P10_c01.jpg scan_box=1084,897,1400,990 size=700x206
2026-12-01 10:46:40 UTC  CROP  P11 P11_c01.jpg scan_box=1277,1011,1467,1070 size=700x217
2026-12-01 10:46:40 UTC  CROP  P12 P12_c01.jpg scan_box=1006,1101,1182,1202 size=700x402
2026-12-01 10:46:40 UTC  CROP  P12 P12_c02.jpg scan_box=1210,1102,1385,1200 size=700x392
2026-12-01 10:46:41 UTC  CROP  P12 P12_c03.jpg scan_box=1380,1116,1568,1209 size=700x346
2026-12-01 10:46:41 UTC  CROP  P13 P13_c01.jpg scan_box=613,1338,858,1417 size=700x226
2026-12-01 10:46:41 UTC  CROP  P13 P13_c02.jpg scan_box=863,1312,1064,1411 size=700x345
2026-12-01 10:46:42 UTC  CROP  P13 P13_c03.jpg scan_box=998,1359,1174,1414 size=700x219
2026-12-01 10:46:42 UTC  CROP  P14 P14_c01.jpg scan_box=1187,1436,1364,1511 size=700x297
2026-12-01 10:46:43 UTC  CROP  P15 P15_c01.jpg scan_box=1125,1537,1511,1598 size=700x111
2026-12-01 10:46:43 UTC  CROP  P16 P16_c01.jpg scan_box=990,1740,1070,1836 size=583x700
2026-12-01 10:46:43 UTC  CROP  P17 P17_c01.jpg scan_box=317,1851,567,1936 size=700x238
2026-12-01 10:46:44 UTC  CROP  P18 P18_c01.jpg scan_box=538,1937,861,2019 size=700x178
2026-12-01 10:46:44 UTC  CROP  P19 P19_c01.jpg scan_box=1338,1944,1416,1996 size=700x467
2026-12-01 10:46:45 UTC  CROP  P20 P20_c01.jpg scan_box=1130,2016,1227,2084 size=700x491
2026-12-01 10:46:45 UTC  CROP  P21 P21_c01.jpg scan_box=1080,2079,1151,2133 size=700x532
2026-12-01 10:49:37 UTC  CROP  P22 P22_c01.jpg scan_box=22,602,271,1197 size=293x700 on=page.jpg
2026-12-01 10:49:38 UTC  CROP  P22 P22_c02.jpg scan_box=22,45,267,621 size=298x700 on=page.jpg
2026-12-01 10:49:38 UTC  CROP  P23 P23_c01.jpg scan_box=152,648,290,1262 size=157x700 on=page.jpg
2026-12-01 10:49:38 UTC  CROP  P24 P24_c01.jpg scan_box=182,137,526,267 size=700x265 on=page.jpg
2026-12-01 10:50:03 UTC  CROP  P19 P19_c02.jpg scan_box=1302,1938,1417,1997 size=700x359
2026-12-01 10:50:04 UTC  CROP  P21 P21_c02.jpg scan_box=1080,2056,1140,2117 size=689x700
2026-12-01 10:50:04 UTC  CROP  P24 P24_c02.jpg scan_box=499,118,876,217 size=700x184 on=page.jpg
2026-12-01 10:51:05 UTC  REFUSED  readings.py: out/seen.tsv has no full row (what the ink shows, and your reading) for: P15, P24. Write those rows, then run this again.
2026-12-01 10:51:11 UTC  READINGS  places=24 letters=44 seen_sha256=288f3938547f77995ccdcb29fbf774a1d79d73a17f77b619fa77aafcb936407c
2026-12-01 10:51:21 UTC  CROP  P09 P09_c02.jpg scan_box=1268,801,1631,886 size=700x164
2026-12-01 10:52:17 UTC  APPLY  places=24 changed=14 page_sha256=1afd2c0a2d9cd008af604328cb182bb3ab1d8c080bb41739e1558ee338b0973d answers_sha256=774233531a1a589a9a5048adbe62b813da1f015996d29266a7c7df1337ae219f unknown_commands=0
2026-12-01 10:52:36 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
