# How the run worked: FIXA16_43_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_199

Page: cote 43, scan 199. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:23 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=13
2026-12-01 10:58:55 UTC  CROP  P01 P01_c01.jpg scan_box=575,83,876,213 size=700x302 on=page.jpg
2026-12-01 10:58:56 UTC  CROP  P01 P01_c02.jpg scan_box=864,68,1322,221 size=700x234 on=page.jpg
2026-12-01 10:58:56 UTC  CROP  P02 P02_c01.jpg scan_box=565,260,701,364 size=700x535
2026-12-01 10:58:56 UTC  CROP  P02 P02_c02.jpg scan_box=855,252,1008,365 size=700x517
2026-12-01 10:58:57 UTC  CROP  P02 P02_c03.jpg scan_box=564,537,911,621 size=700x169
2026-12-01 10:58:57 UTC  CROP  P03 P03_c01.jpg scan_box=175,672,564,805 size=700x239
2026-12-01 10:59:12 UTC  CROP  P04 P04_c01.jpg scan_box=774,644,1100,777 size=700x286
2026-12-01 10:59:13 UTC  CROP  P04 P04_c02.jpg scan_box=1161,668,1496,775 size=700x224
2026-12-01 10:59:13 UTC  CROP  P05 P05_c01.jpg scan_box=788,843,1071,968 size=700x309
2026-12-01 10:59:13 UTC  CROP  P05 P05_c02.jpg scan_box=1085,854,1467,961 size=700x196
2026-12-01 10:59:14 UTC  CROP  P06 P06_c01.jpg scan_box=697,997,1091,1161 size=700x291
2026-12-01 10:59:14 UTC  CROP  P07 P07_c01.jpg scan_box=652,1209,1002,1305 size=700x192
2026-12-01 10:59:32 UTC  CROP  P04 P04_c03.jpg scan_box=1069,709,1169,775 size=700x462
2026-12-01 10:59:33 UTC  CROP  P08 P08_c01.jpg scan_box=598,1365,779,1483 size=700x456
2026-12-01 10:59:33 UTC  CROP  P08 P08_c02.jpg scan_box=788,1379,1005,1478 size=700x319
2026-12-01 10:59:34 UTC  CROP  P08 P08_c03.jpg scan_box=600,1470,1023,1611 size=700x233
2026-12-01 10:59:34 UTC  CROP  P08 P08_c04.jpg scan_box=625,1601,849,1756 size=700x484
2026-12-01 10:59:34 UTC  CROP  P08 P08_c05.jpg scan_box=229,1556,577,1787 size=700x465
2026-12-01 10:59:47 UTC  CROP  P09 P09_c01.jpg scan_box=1124,1321,1340,1406 size=700x275 on=G02
2026-12-01 10:59:47 UTC  CROP  P09 P09_c02.jpg scan_box=1343,1310,1621,1406 size=700x242 on=G02
2026-12-01 10:59:47 UTC  CROP  P09 P09_c03.jpg scan_box=1204,1131,1325,1250 size=700x688 on=G02
2026-12-01 10:59:48 UTC  CROP  P09 P09_c04.jpg scan_box=1404,1184,1597,1315 size=700x475 on=G02
2026-12-01 10:59:48 UTC  CROP  P10 P10_c01.jpg scan_box=1135,1410,1639,1534 size=700x172 on=G02
2026-12-01 10:59:49 UTC  CROP  P10 P10_c02.jpg scan_box=1393,1523,1528,1643 size=700x622 on=G02
2026-12-01 10:59:49 UTC  CROP  P11 P11_c01.jpg scan_box=237,1860,525,2035 size=700x425
2026-12-01 11:00:21 UTC  CROP  P11 P11_c02.jpg scan_box=514,1916,634,2012 size=700x560
2026-12-01 11:00:21 UTC  CROP  P12 P12_c01.jpg scan_box=1087,1626,1598,1732 size=700x145 on=G02
2026-12-01 11:00:22 UTC  CROP  P13 P13_c01.jpg scan_box=1074,1845,1277,1955 size=700x379
2026-12-01 11:00:22 UTC  CROP  P13 P13_c02.jpg scan_box=1063,1960,1269,2068 size=700x367
2026-12-01 11:00:23 UTC  CROP  P14 P14_c01.jpg scan_box=137,792,735,1147 size=700x416
2026-12-01 11:00:23 UTC  CROP  P02 P02_c04.jpg scan_box=1106,295,1283,363 size=700x269
2026-12-01 11:00:56 UTC  READINGS  places=14 letters=27 seen_sha256=3b4258f3af9c770d88ed340697ea5629b47032ccc1f021a28e3716525b5a877a
2026-12-01 11:01:25 UTC  CROP  P14 P14_c02.jpg scan_box=106,929,427,1117 size=700x410
2026-12-01 11:01:26 UTC  CROP  P14 P14_c03.jpg scan_box=354,815,606,979 size=700x456
2026-12-01 11:01:26 UTC  CROP  P11 P11_c03.jpg scan_box=428,1971,539,2047 size=700x479
2026-12-01 11:01:27 UTC  CROP  P11 P11_c04.jpg scan_box=418,1832,547,1899 size=700x364
2026-12-01 11:01:27 UTC  CROP  P08 P08_c06.jpg scan_box=761,1657,837,1753 size=554x700 on=G02
2026-12-01 11:01:27 UTC  CROP  P01 P01_c03.jpg scan_box=1009,118,1185,187 size=700x274 on=page.jpg
2026-12-01 11:02:39 UTC  APPLY  places=14 changed=7 page_sha256=a6021e0681c76d12d951126569319ad0906b15ba2e0fc446e5b17c1f90f0644e answers_sha256=1a662f9b80d3a9a41e940509ae5608447c7b2b1346154221be1e63cb2cb59658 unknown_commands=0
2026-12-01 11:03:07 UTC  DONE  all conditions hold
2026-12-01 11:33:59 UTC  DONE  all conditions hold
```
