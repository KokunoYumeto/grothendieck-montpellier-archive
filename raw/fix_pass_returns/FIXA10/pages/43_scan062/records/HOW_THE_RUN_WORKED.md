# How the run worked: FIXA10_43_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_062

Page: cote 43, scan 62. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:29:30 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=0
2026-12-01 10:30:01 UTC  CROP  P01 P01_c01.jpg scan_box=191,39,265,159 size=432x700
2026-12-01 10:30:01 UTC  CROP  P01 P01_c02.jpg scan_box=269,54,349,129 size=700x656
2026-12-01 10:30:01 UTC  CROP  P01 P01_c03.jpg scan_box=366,66,487,156 size=700x521
2026-12-01 10:30:01 UTC  CROP  P01 P01_c04.jpg scan_box=372,150,465,266 size=561x700
2026-12-01 10:30:01 UTC  CROP  P01 P01_c05.jpg scan_box=252,15,617,58 size=700x82
2026-12-01 10:30:02 UTC  CROP  P02 P02_c01.jpg scan_box=283,151,379,196 size=700x328
2026-12-01 10:30:02 UTC  CROP  P03 P03_c01.jpg scan_box=221,343,428,441 size=700x331 on=G02
2026-12-01 10:30:02 UTC  CROP  P03 P03_c02.jpg scan_box=175,476,465,564 size=700x212 on=G02
2026-12-01 10:30:02 UTC  CROP  P03 P03_c03.jpg scan_box=149,563,571,709 size=700x242 on=page.jpg
2026-12-01 10:30:18 UTC  CROP  P03 P03_c04.jpg scan_box=187,693,590,878 size=700x321 on=page.jpg
2026-12-01 10:30:18 UTC  CROP  P04 P04_c01.jpg scan_box=568,383,736,456 size=700x304 on=G02
2026-12-01 10:30:18 UTC  CROP  P04 P04_c02.jpg scan_box=724,385,905,455 size=700x271 on=G02
2026-12-01 10:30:18 UTC  CROP  P04 P04_c03.jpg scan_box=595,454,895,493 size=700x91 on=G02
2026-12-01 10:30:18 UTC  CROP  P05 P05_c01.jpg scan_box=603,545,802,630 size=700x299 on=G02
2026-12-01 10:30:18 UTC  CROP  P06 P06_c01.jpg scan_box=773,624,946,863 size=507x700 on=page.jpg
2026-12-01 10:30:19 UTC  CROP  P06 P06_c02.jpg scan_box=858,714,1179,784 size=700x153 on=G03
2026-12-01 10:30:19 UTC  CROP  P07 P07_c01.jpg scan_box=1032,777,1208,866 size=700x354 on=G03
2026-12-01 10:30:19 UTC  CROP  P08 P08_c01.jpg scan_box=214,885,440,981 size=700x297 on=page.jpg
2026-12-01 10:30:39 UTC  CROP  P09 P09_c01.jpg scan_box=261,1058,349,1161 size=598x700 on=G04
2026-12-01 10:30:39 UTC  CROP  P09 P09_c02.jpg scan_box=271,1167,363,1312 size=444x700 on=G04
2026-12-01 10:30:39 UTC  CROP  P10 P10_c01.jpg scan_box=758,965,1001,1063 size=700x282 on=G04
2026-12-01 10:30:39 UTC  CROP  P10 P10_c02.jpg scan_box=1000,961,1223,1054 size=700x292 on=G04
2026-12-01 10:30:39 UTC  CROP  P11 P11_c01.jpg scan_box=767,1099,1070,1224 size=700x289 on=G04
2026-12-01 10:30:39 UTC  CROP  P11 P11_c02.jpg scan_box=1081,1090,1263,1179 size=700x342 on=G04
2026-12-01 10:30:39 UTC  CROP  P11 P11_c03.jpg scan_box=826,1223,1035,1310 size=700x291 on=G04
2026-12-01 10:30:39 UTC  CROP  P11 P11_c04.jpg scan_box=808,1307,1065,1445 size=700x376 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P12 P12_c01.jpg scan_box=95,1449,460,1602 size=700x293 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P12 P12_c02.jpg scan_box=428,1483,762,1595 size=700x235 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P12 P12_c03.jpg scan_box=252,1571,735,1725 size=700x223 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P12 P12_c04.jpg scan_box=379,1705,735,1832 size=700x250 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P13 P13_c01.jpg scan_box=900,1468,1180,1614 size=700x365 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P14 P14_c01.jpg scan_box=930,1916,1072,2059 size=695x700 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P15 P15_c01.jpg scan_box=1076,1916,1218,2062 size=681x700 on=page.jpg
2026-12-01 10:30:55 UTC  CROP  P16 P16_c01.jpg scan_box=1306,1937,1527,2103 size=700x526 on=G05
2026-12-01 10:31:08 UTC  CROP  P14 P14_c02.jpg scan_box=934,1640,1180,1932 size=590x700 on=page.jpg
2026-12-01 10:31:08 UTC  CROP  P15 P15_c02.jpg scan_box=712,1935,1195,2066 size=700x190 on=page.jpg
2026-12-01 10:31:08 UTC  CROP  P17 P17_c01.jpg scan_box=259,18,582,57 size=700x85 on=G01
2026-12-01 10:31:08 UTC  CROP  P17 P17_c02.jpg scan_box=463,151,650,203 size=700x195 on=G01
2026-12-01 10:31:08 UTC  CROP  P17 P17_c03.jpg scan_box=358,756,594,844 size=700x261 on=G03
2026-12-01 10:31:08 UTC  CROP  P18 P18_c01.jpg scan_box=1238,773,1598,874 size=700x196 on=G03
2026-12-01 10:31:08 UTC  CROP  P18 P18_c02.jpg scan_box=1301,872,1598,970 size=700x231 on=G03
2026-12-01 10:31:08 UTC  CROP  P18 P18_c03.jpg scan_box=1351,988,1637,1117 size=700x316 on=G04
2026-12-01 10:31:45 UTC  READINGS  places=18 letters=36 seen_sha256=67c626516a2917eeed7ca8225e667d55a7ecd7a7a4c6862acd5f931768f7496c
2026-12-01 10:32:02 UTC  CROP  P10 P10_c03.jpg scan_box=1010,967,1132,1049 size=700x470 on=G04
2026-12-01 10:32:03 UTC  CROP  P11 P11_c05.jpg scan_box=1189,1085,1264,1180 size=553x700 on=G04
2026-12-01 10:32:03 UTC  CROP  P12 P12_c05.jpg scan_box=287,1426,467,1583 size=700x611 on=page.jpg
2026-12-01 10:32:03 UTC  CROP  P13 P13_c02.jpg scan_box=1041,1502,1275,1633 size=700x392 on=page.jpg
2026-12-01 10:32:03 UTC  CROP  P17 P17_c04.jpg scan_box=336,19,590,54 size=700x96 on=G01
2026-12-01 10:32:03 UTC  CROP  P18 P18_c04.jpg scan_box=1267,828,1655,1039 size=700x381 on=page.jpg
2026-12-01 10:32:03 UTC  CROP  P01 P01_c06.jpg scan_box=277,43,344,88 size=700x470 on=G01
2026-12-01 10:33:05 UTC  APPLY  places=18 changed=10 page_sha256=f8b701e52d288b34f0dcd35fe27bab98ce3e81d31441779fda6b25931862dc48 answers_sha256=59ed5bef1ef3ca1eaf8e05f2c65392f04b2cd71a759e2b91db24601347cd21cd unknown_commands=0
2026-12-01 10:33:18 UTC  DONE  all conditions hold
2026-12-01 10:52:39 UTC  DONE  all conditions hold
```
