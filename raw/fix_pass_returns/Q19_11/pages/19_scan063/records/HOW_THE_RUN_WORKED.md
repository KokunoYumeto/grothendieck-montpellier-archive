# How the run worked: Q19_11_19_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_11_19_063

Page: cote 19, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:02 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=33
2026-12-02 08:49:59 UTC  CROP  P01 P01_c01.jpg scan_box=122,127,319,214 size=700x309
2026-12-02 08:49:59 UTC  CROP  P02 P02_c01.jpg scan_box=122,124,216,218 size=700x700
2026-12-02 08:49:59 UTC  CROP  P03 P03_c01.jpg scan_box=237,123,318,214 size=623x700
2026-12-02 08:50:00 UTC  CROP  P04 P04_c01.jpg scan_box=250,192,599,330 size=700x277
2026-12-02 08:50:00 UTC  CROP  P04 P04_c02.jpg scan_box=367,432,604,527 size=700x281
2026-12-02 08:50:00 UTC  CROP  P05 P05_c01.jpg scan_box=977,234,1286,313 size=700x179
2026-12-02 08:50:00 UTC  CROP  P06 P06_c01.jpg scan_box=1393,352,1711,456 size=700x229
2026-12-02 08:50:00 UTC  CROP  P07 P07_c01.jpg scan_box=752,470,848,558 size=700x642
2026-12-02 08:50:01 UTC  CROP  P08 P08_c01.jpg scan_box=719,520,1164,602 size=700x129
2026-12-02 08:50:01 UTC  CROP  P10 P10_c01.jpg scan_box=903,801,1018,865 size=700x390
2026-12-02 08:50:01 UTC  CROP  P12 P12_c01.jpg scan_box=1356,839,1527,905 size=700x270
2026-12-02 08:50:01 UTC  CROP  P13 P13_c01.jpg scan_box=453,959,582,1032 size=700x396
2026-12-02 08:50:01 UTC  CROP  P14 P14_c01.jpg scan_box=641,935,829,1004 size=700x257
2026-12-02 08:50:01 UTC  CROP  P16 P16_c01.jpg scan_box=865,1036,1023,1130 size=700x416
2026-12-02 08:50:01 UTC  CROP  P17 P17_c01.jpg scan_box=1183,1025,1489,1114 size=700x204
2026-12-02 08:50:02 UTC  CROP  P18 P18_c01.jpg scan_box=1508,967,1711,1088 size=700x417
2026-12-02 08:50:02 UTC  CROP  P19 P19_c01.jpg scan_box=511,1169,751,1272 size=700x300
2026-12-02 08:50:02 UTC  CROP  P20 P20_c01.jpg scan_box=476,1280,685,1359 size=700x265
2026-12-02 08:50:02 UTC  CROP  P22 P22_c01.jpg scan_box=788,1452,978,1531 size=700x291
2026-12-02 08:50:02 UTC  CROP  P22 P22_c02.jpg scan_box=1183,1425,1417,1518 size=700x278
2026-12-02 08:50:02 UTC  CROP  P23 P23_c01.jpg scan_box=513,1584,642,1671 size=700x472
2026-12-02 08:50:03 UTC  CROP  P24 P24_c01.jpg scan_box=697,1552,806,1651 size=700x636
2026-12-02 08:50:03 UTC  CROP  P25 P25_c01.jpg scan_box=1198,1523,1438,1631 size=700x315
2026-12-02 08:50:03 UTC  CROP  P26 P26_c01.jpg scan_box=696,1648,852,1736 size=700x395
2026-12-02 08:50:03 UTC  CROP  P28 P28_c01.jpg scan_box=361,1786,478,1847 size=700x365
2026-12-02 08:50:03 UTC  CROP  P29 P29_c01.jpg scan_box=1544,1697,1658,1775 size=700x479
2026-12-02 08:50:03 UTC  CROP  P31 P31_c01.jpg scan_box=503,1922,850,2043 size=700x244
2026-12-02 08:50:03 UTC  CROP  P33 P33_c01.jpg scan_box=1599,1906,1700,1982 size=700x527
2026-12-02 08:50:04 UTC  CROP  P35 P35_c01.jpg scan_box=1341,459,1712,675 size=700x408 on=G02
2026-12-02 08:50:04 UTC  CROP  P36 P36_c01.jpg scan_box=56,1542,379,1744 size=700x438
2026-12-02 08:50:04 UTC  CROP  P37 P37_c01.jpg scan_box=40,1666,324,1924 size=700x636
2026-12-02 08:51:48 UTC  READINGS  places=29 letters=57 seen_sha256=46462075aa6718c62504bf908079475c80ec8331c5ddc7e30b8ac60c61d545df
2026-12-02 08:53:21 UTC  CROP  P04 P04_c03.jpg scan_box=541,210,617,313 size=517x700
2026-12-02 08:53:21 UTC  CROP  P36 P36_c02.jpg scan_box=1353,467,1710,660 size=700x378 on=G02
2026-12-02 08:53:22 UTC  CROP  P37 P37_c02.jpg scan_box=199,1624,349,1727 size=700x481
2026-12-02 08:55:47 UTC  APPLY  places=29 changed=8 page_sha256=0e1d5664070f65ff84b56f9a00320b6443bdb31216e4480859cd356cd1565799 answers_sha256=3d6d295bad3748cfa8d2c66809931e44386f8ab1f0509750a62ccae7e9d37085 unknown_commands=0
2026-12-02 08:55:47 UTC  DONE  all conditions hold
2026-12-02 09:07:01 UTC  DONE  all conditions hold
```
