# How the run worked: FIXA66_83_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_088

Page: cote 83, scan 88. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:59:46 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=0
2026-12-01 11:02:57 UTC  CROP  P01 P01_c01.jpg scan_box=542,175,668,236 size=700x339
2026-12-01 11:03:11 UTC  CROP  P02 P02_c01.jpg scan_box=563,269,638,330 size=700x569
2026-12-01 11:03:24 UTC  CROP  P03 P03_c01.jpg scan_box=1243,289,1587,359 size=700x142
2026-12-01 11:03:33 UTC  CROP  P04 P04_c01.jpg scan_box=1321,371,1423,454 size=700x570
2026-12-01 11:03:40 UTC  CROP  P05 P05_c01.jpg scan_box=641,595,921,665 size=700x175 on=G02
2026-12-01 11:03:46 UTC  CROP  P05 P05_c02.jpg scan_box=660,683,925,745 size=700x164 on=G02
2026-12-01 11:03:57 UTC  CROP  P05 P05_c03.jpg scan_box=952,278,1291,450 size=700x355 on=page.jpg
2026-12-01 11:04:01 UTC  CROP  P05 P05_c04.jpg scan_box=580,763,764,856 size=700x354 on=G03
2026-12-01 11:04:09 UTC  CROP  P08 P08_c01.jpg scan_box=864,1072,1029,1146 size=700x314 on=G04
2026-12-01 11:04:15 UTC  CROP  P09 P09_c01.jpg scan_box=398,1295,912,1470 size=700x238 on=page.jpg
2026-12-01 11:04:22 UTC  CROP  P09 P09_c02.jpg scan_box=1035,1275,1382,1355 size=700x161 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P09 P09_c03.jpg scan_box=1342,1271,1665,1359 size=700x191 on=page.jpg
2026-12-01 11:04:34 UTC  CROP  P09 P09_c04.jpg scan_box=1031,1374,1358,1478 size=700x223 on=page.jpg
2026-12-01 11:04:38 UTC  CROP  P09 P09_c05.jpg scan_box=1346,1370,1661,1474 size=700x231 on=page.jpg
2026-12-01 11:04:41 UTC  CROP  P10 P10_c01.jpg scan_box=426,1733,592,1806 size=700x308
2026-12-01 11:04:52 UTC  CROP  P11 P11_c01.jpg scan_box=1216,1623,1380,1693 size=700x299
2026-12-01 11:04:57 UTC  CROP  P11 P11_c02.jpg scan_box=1188,1717,1558,1787 size=700x132
2026-12-01 11:05:03 UTC  CROP  P12 P12_c01.jpg scan_box=528,1840,839,1911 size=700x160 on=G06
2026-12-01 11:05:12 UTC  CROP  P12 P12_c02.jpg scan_box=780,1824,1203,1900 size=700x126 on=G06
2026-12-01 11:05:15 UTC  CROP  P12 P12_c03.jpg scan_box=555,1938,925,2009 size=700x134 on=G06
2026-12-01 11:05:18 UTC  CROP  P12 P12_c04.jpg scan_box=916,1910,1204,1976 size=700x160 on=G06
2026-12-01 11:05:21 UTC  CROP  P12 P12_c05.jpg scan_box=1325,1807,1606,1878 size=700x177 on=G06
2026-12-01 11:05:23 UTC  CROP  P12 P12_c06.jpg scan_box=1335,1883,1636,1950 size=700x156 on=G06
2026-12-01 11:05:29 UTC  CROP  P13 P13_c01.jpg scan_box=442,2119,829,2243 size=700x224 on=page.jpg
2026-12-01 11:05:31 UTC  CROP  P13 P13_c02.jpg scan_box=812,2092,1255,2208 size=700x183 on=page.jpg
2026-12-01 11:05:33 UTC  CROP  P14 P14_c01.jpg scan_box=338,1466,645,1678 size=700x483 on=page.jpg
2026-12-01 11:05:35 UTC  CROP  P15 P15_c01.jpg scan_box=39,1976,327,2116 size=700x340 on=page.jpg
2026-12-01 11:06:14 UTC  CROP  P03 P03_c02.jpg scan_box=1325,273,1435,339 size=700x420
2026-12-01 11:06:14 UTC  CROP  P05 P05_c05.jpg scan_box=1248,596,1645,688 size=700x162 on=G02
2026-12-01 11:06:14 UTC  CROP  P05 P05_c06.jpg scan_box=986,684,1135,746 size=700x291 on=G02
2026-12-01 11:06:14 UTC  CROP  P06 P06_c01.jpg scan_box=233,844,470,918 size=700x219 on=G04
2026-12-01 11:06:14 UTC  CROP  P07 P07_c01.jpg scan_box=467,858,906,922 size=700x102 on=G04
2026-12-01 11:06:14 UTC  CROP  P09 P09_c06.jpg scan_box=242,1482,518,1658 size=700x446 on=page.jpg
2026-12-01 11:06:14 UTC  CROP  P09 P09_c07.jpg scan_box=840,1466,1131,1650 size=700x443 on=page.jpg
2026-12-01 11:06:14 UTC  CROP  P09 P09_c08.jpg scan_box=1031,1271,1151,1351 size=700x467 on=page.jpg
2026-12-01 11:06:14 UTC  CROP  P12 P12_c07.jpg scan_box=35,1813,522,2016 size=700x292 on=page.jpg
2026-12-01 11:06:14 UTC  CROP  P14 P14_c02.jpg scan_box=59,1378,227,1510 size=700x550 on=page.jpg
2026-12-01 11:06:14 UTC  CROP  P15 P15_c02.jpg scan_box=19,2263,143,2359 size=700x542 on=page.jpg
2026-12-01 11:07:10 UTC  READINGS  places=15 letters=25 seen_sha256=40497c4fca43c8c7815d37c7386f51c67b332bbac001b6e6abbdf3db38f95951
2026-12-01 11:08:14 UTC  CROP  P14 P14_c03.jpg scan_box=1250,599,1329,667 size=700x603 on=G02
2026-12-01 11:08:14 UTC  CROP  P13 P13_c03.jpg scan_box=442,2131,574,2235 size=700x552 on=page.jpg
2026-12-01 11:08:14 UTC  CROP  P12 P12_c08.jpg scan_box=1568,1870,1643,1947 size=682x700 on=G06
2026-12-01 11:08:14 UTC  CROP  P12 P12_c09.jpg scan_box=35,1872,175,2004 size=700x660 on=page.jpg
2026-12-01 11:09:15 UTC  APPLY  places=15 changed=4 page_sha256=aa6cad7345d1c5dc47780c7eaa73babbe111e1c8ddbd983eb3e44a2a3c8a1825 answers_sha256=3a047f84bcdc5d80acb01478b77f1e3518fae407fe06f71db8a1809ccdc15dce unknown_commands=0
2026-12-01 11:09:43 UTC  DONE  all conditions hold
2026-12-01 15:43:52 UTC  DONE  all conditions hold
```
