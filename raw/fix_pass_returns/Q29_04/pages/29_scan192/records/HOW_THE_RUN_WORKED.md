# How the run worked: Q29_04_29_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_04_29_192

Page: cote 29, scan 192. Written by tools/done.py from out/progress.log, 2026-12-03 12:42:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:35:50 UTC  PLACES  places=25 pictures=5 his=4 placed_by_map=34
2026-12-03 12:37:07 UTC  CROP  P03 P03_c01.jpg scan_box=1380,172,1589,225 size=700x178
2026-12-03 12:37:07 UTC  CROP  P04 P04_c01.jpg scan_box=413,315,571,381 size=700x292
2026-12-03 12:37:07 UTC  CROP  P06 P06_c01.jpg scan_box=1140,377,1207,428 size=700x533
2026-12-03 12:37:07 UTC  CROP  P07 P07_c01.jpg scan_box=1352,374,1528,437 size=700x251
2026-12-03 12:37:07 UTC  CROP  P08 P08_c01.jpg scan_box=1413,455,1463,504 size=700x686
2026-12-03 12:37:08 UTC  CROP  P09 P09_c01.jpg scan_box=152,451,331,613 size=700x634
2026-12-03 12:37:08 UTC  CROP  P11 P11_c01.jpg scan_box=299,678,604,738 size=700x138
2026-12-03 12:37:08 UTC  CROP  P12 P12_c01.jpg scan_box=1325,642,1560,721 size=700x235
2026-12-03 12:37:08 UTC  CROP  P13 P13_c01.jpg scan_box=778,725,868,798 size=700x568
2026-12-03 12:37:08 UTC  CROP  P14 P14_c01.jpg scan_box=1151,721,1526,794 size=700x136
2026-12-03 12:37:08 UTC  CROP  P15 P15_c01.jpg scan_box=465,837,586,905 size=700x393 on=G03
2026-12-03 12:37:09 UTC  CROP  P18 P18_c01.jpg scan_box=144,948,359,1179 size=652x700
2026-12-03 12:37:09 UTC  CROP  P19 P19_c01.jpg scan_box=1007,1211,1339,1308 size=700x205
2026-12-03 12:37:09 UTC  CROP  P20 P20_c01.jpg scan_box=611,1351,760,1415 size=700x301
2026-12-03 12:37:09 UTC  CROP  P23 P23_c01.jpg scan_box=266,1437,518,1509 size=700x200
2026-12-03 12:37:09 UTC  CROP  P25 P25_c01.jpg scan_box=1276,1391,1497,1466 size=700x238
2026-12-03 12:37:09 UTC  CROP  P27 P27_c01.jpg scan_box=1043,1476,1274,1564 size=700x267
2026-12-03 12:37:09 UTC  CROP  P30 P30_c01.jpg scan_box=922,1582,1434,1657 size=700x103
2026-12-03 12:37:09 UTC  CROP  P31 P31_c01.jpg scan_box=1467,1546,1577,1626 size=700x509
2026-12-03 12:37:10 UTC  CROP  P33 P33_c01.jpg scan_box=1394,1605,1490,1681 size=700x554
2026-12-03 12:37:10 UTC  CROP  P34 P34_c01.jpg scan_box=266,1797,534,1951 size=700x402
2026-12-03 12:37:10 UTC  CROP  P34 P34_c02.jpg scan_box=1322,1757,1666,1971 size=700x435
2026-12-03 12:37:10 UTC  CROP  P34 P34_c03.jpg scan_box=287,2032,629,2109 size=700x158
2026-12-03 12:38:54 UTC  READINGS  places=25 letters=50 seen_sha256=4385a1d6ee24cc4f9542e51c08f43b83660beafdc24a43d17647f50c2a69c582
2026-12-03 12:40:29 UTC  CROP  P24 P24_c01.jpg scan_box=634,1425,984,1493 size=700x136
2026-12-03 12:40:29 UTC  CROP  P28 P28_c01.jpg scan_box=1312,1486,1524,1560 size=700x244
2026-12-03 12:40:29 UTC  CROP  P32 P32_c01.jpg scan_box=1550,1545,1664,1622 size=700x473 on=G05
2026-12-03 12:40:29 UTC  CROP  P34 P34_c04.jpg scan_box=1110,1693,1366,1769 size=700x208
2026-12-03 12:40:30 UTC  CROP  P34 P34_c05.jpg scan_box=389,1876,743,1958 size=700x162
2026-12-03 12:40:30 UTC  CROP  P34 P34_c06.jpg scan_box=824,1922,1324,2011 size=700x125
2026-12-03 12:42:24 UTC  APPLY  places=25 changed=12 page_sha256=c0210544603d9bc8a09e31b1e3c4b98330b2af5ee45668c45fcf2eea3e5b19b5 answers_sha256=f5312852383358fffd332fd69ac466fa2dd6ac34c1471a7c72c40d679a621720 unknown_commands=0
2026-12-03 12:42:25 UTC  DONE  all conditions hold
```
