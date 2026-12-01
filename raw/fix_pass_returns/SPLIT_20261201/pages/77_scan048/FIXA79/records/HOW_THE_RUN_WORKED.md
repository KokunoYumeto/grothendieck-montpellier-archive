# How the run worked: FIXA79_77_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA79_77_048

Page: cote 77, scan 48. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:13:06 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=26
2026-12-01 15:13:33 UTC  CROP  P02 P02_c01.jpg scan_box=866,96,1428,215 size=700x148
2026-12-01 15:13:34 UTC  CROP  P03 P03_c01.jpg scan_box=340,364,983,459 size=700x103
2026-12-01 15:13:34 UTC  CROP  P04 P04_c01.jpg scan_box=1018,353,1528,444 size=700x125
2026-12-01 15:13:34 UTC  CROP  P05 P05_c01.jpg scan_box=1396,452,1547,517 size=700x301
2026-12-01 15:13:34 UTC  CROP  P06 P06_c01.jpg scan_box=1455,532,1649,604 size=700x260
2026-12-01 15:13:34 UTC  CROP  P07 P07_c01.jpg scan_box=1215,602,1664,703 size=700x157
2026-12-01 15:13:34 UTC  CROP  P08 P08_c01.jpg scan_box=684,730,1130,814 size=700x132
2026-12-01 15:13:34 UTC  CROP  P10 P10_c01.jpg scan_box=947,804,1132,903 size=700x375 on=G02
2026-12-01 15:13:34 UTC  CROP  P12 P12_c01.jpg scan_box=1315,882,1383,961 size=603x700
2026-12-01 15:13:34 UTC  CROP  P14 P14_c01.jpg scan_box=1469,882,1538,963 size=596x700
2026-12-01 15:13:34 UTC  CROP  P15 P15_c01.jpg scan_box=623,1093,733,1175 size=700x522
2026-12-01 15:13:34 UTC  CROP  P15 P15_c02.jpg scan_box=821,1054,1016,1153 size=700x355
2026-12-01 15:13:34 UTC  CROP  P15 P15_c03.jpg scan_box=1023,1050,1214,1140 size=700x330
2026-12-01 15:13:34 UTC  CROP  P16 P16_c01.jpg scan_box=833,1167,1008,1275 size=700x432
2026-12-01 15:13:34 UTC  CROP  P17 P17_c01.jpg scan_box=409,1318,497,1401 size=700x660
2026-12-01 15:13:34 UTC  CROP  P19 P19_c01.jpg scan_box=952,1431,1651,1523 size=700x92
2026-12-01 15:13:34 UTC  CROP  P21 P21_c01.jpg scan_box=274,1764,546,1853 size=700x229
2026-12-01 15:13:34 UTC  CROP  P22 P22_c01.jpg scan_box=303,1832,549,1966 size=700x381
2026-12-01 15:13:34 UTC  CROP  P23 P23_c01.jpg scan_box=457,1803,796,1950 size=700x304
2026-12-01 15:13:34 UTC  CROP  P25 P25_c01.jpg scan_box=1430,1821,1532,1887 size=700x453
2026-12-01 15:13:34 UTC  CROP  P26 P26_c01.jpg scan_box=348,1950,494,2063 size=700x542
2026-12-01 15:13:34 UTC  CROP  P27 P27_c01.jpg scan_box=483,1948,694,2042 size=700x312
2026-12-01 15:13:35 UTC  CROP  P29 P29_c01.jpg scan_box=281,2069,486,2153 size=700x287
2026-12-01 15:13:35 UTC  CROP  P30 P30_c01.jpg scan_box=644,2013,797,2071 size=700x265
2026-12-01 15:13:35 UTC  CROP  P31 P31_c01.jpg scan_box=895,2045,994,2113 size=700x481
2026-12-01 15:13:35 UTC  CROP  P34 P34_c01.jpg scan_box=657,2231,996,2305 size=700x153
2026-12-01 15:13:35 UTC  CROP  P35 P35_c01.jpg scan_box=128,1400,388,1579 size=700x482
2026-12-01 15:13:35 UTC  CROP  P35 P35_c02.jpg scan_box=13,1589,220,1811 size=653x700
2026-12-01 15:14:05 UTC  CROP  P07 P07_c02.jpg scan_box=514,603,1178,715 size=700x118
2026-12-01 15:14:05 UTC  CROP  P21 P21_c02.jpg scan_box=311,1769,404,1861 size=700x692
2026-12-01 15:14:06 UTC  CROP  P34 P34_c02.jpg scan_box=657,2239,748,2306 size=700x515
2026-12-01 15:14:38 UTC  READINGS  places=27 letters=46 seen_sha256=e1ff05a1f1be94f4a6468d168cdb8496835699184be4814602744a5445f3af5a
2026-12-01 15:15:11 UTC  CROP  P08 P08_c02.jpg scan_box=835,719,942,804 size=700x556
2026-12-01 15:15:12 UTC  CROP  P08 P08_c03.jpg scan_box=1029,730,1139,810 size=700x509
2026-12-01 15:15:13 UTC  CROP  P27 P27_c02.jpg scan_box=459,1956,563,2045 size=700x599
2026-12-01 15:15:13 UTC  CROP  P02 P02_c02.jpg scan_box=868,94,1110,216 size=700x353
2026-12-01 15:15:14 UTC  CROP  P07 P07_c03.jpg scan_box=1616,605,1666,700 size=368x700
2026-12-01 15:16:36 UTC  APPLY  places=27 changed=7 page_sha256=fc0428ade830589e038a42ae63636de905f88e6317901de447c964ecd8eeaed7 answers_sha256=9c4464bf579f9c42711036e9e0648bc920de3629109b56d2d00cd6e9d686f640 unknown_commands=0
2026-12-01 15:16:53 UTC  DONE  all conditions hold
2026-12-01 15:43:02 UTC  DONE  all conditions hold
```
