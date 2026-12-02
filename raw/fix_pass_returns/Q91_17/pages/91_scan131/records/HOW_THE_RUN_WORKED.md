# How the run worked: Q91_17_91_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_17_91_131

Page: cote 91, scan 131. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:49 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=44
2026-12-02 12:31:09 UTC  CROP  P02 P02_c01.jpg scan_box=849,313,1065,396 size=700x269
2026-12-02 12:31:10 UTC  CROP  P07 P07_c01.jpg scan_box=591,574,927,666 size=700x192
2026-12-02 12:31:10 UTC  CROP  P08 P08_c01.jpg scan_box=427,699,658,779 size=700x242
2026-12-02 12:31:10 UTC  CROP  P10 P10_c01.jpg scan_box=1003,706,1199,773 size=700x239
2026-12-02 12:31:10 UTC  CROP  P13 P13_c01.jpg scan_box=645,983,1119,1067 size=700x124
2026-12-02 12:31:10 UTC  CROP  P14 P14_c01.jpg scan_box=526,1066,903,1166 size=700x186
2026-12-02 12:31:11 UTC  CROP  P17 P17_c01.jpg scan_box=1063,1155,1176,1240 size=700x527
2026-12-02 12:31:11 UTC  CROP  P20 P20_c01.jpg scan_box=940,1265,1019,1336 size=700x629
2026-12-02 12:31:11 UTC  CROP  P22 P22_c01.jpg scan_box=319,1340,650,1424 size=700x178
2026-12-02 12:31:11 UTC  CROP  P24 P24_c01.jpg scan_box=244,1438,639,1518 size=700x142
2026-12-02 12:31:11 UTC  CROP  P25 P25_c01.jpg scan_box=909,1424,1158,1520 size=700x270
2026-12-02 12:31:11 UTC  CROP  P25 P25_c02.jpg scan_box=1155,1423,1586,1521 size=700x159
2026-12-02 12:31:12 UTC  CROP  P26 P26_c01.jpg scan_box=534,1528,720,1604 size=700x286
2026-12-02 12:31:12 UTC  CROP  P27 P27_c01.jpg scan_box=1080,1523,1242,1608 size=700x367
2026-12-02 12:31:12 UTC  CROP  P30 P30_c01.jpg scan_box=432,1782,608,1855 size=700x290
2026-12-02 12:31:12 UTC  CROP  P31 P31_c01.jpg scan_box=1043,1807,1255,1888 size=700x267
2026-12-02 12:31:12 UTC  CROP  P33 P33_c01.jpg scan_box=1263,1887,1618,1947 size=700x118
2026-12-02 12:31:13 UTC  CROP  P34 P34_c01.jpg scan_box=699,1952,1035,2010 size=700x121
2026-12-02 12:31:13 UTC  CROP  P35 P35_c01.jpg scan_box=1082,1935,1225,2012 size=700x377
2026-12-02 12:31:13 UTC  CROP  P37 P37_c01.jpg scan_box=1300,1928,1481,2008 size=700x309
2026-12-02 12:31:13 UTC  CROP  P40 P40_c01.jpg scan_box=934,2050,1436,2121 size=700x99
2026-12-02 12:31:13 UTC  CROP  P41 P41_c01.jpg scan_box=357,2103,532,2150 size=700x188
2026-12-02 12:31:13 UTC  CROP  P43 P43_c01.jpg scan_box=488,2094,802,2157 size=700x140
2026-12-02 12:31:14 UTC  CROP  P45 P45_c01.jpg scan_box=1236,319,1671,477 size=700x254 on=G01
2026-12-02 12:31:14 UTC  CROP  P46 P46_c01.jpg scan_box=7,1299,445,1829 size=578x700 on=page.jpg
2026-12-02 12:31:14 UTC  CROP  X01 X01_c01.jpg scan_box=1183,648,1436,724 size=700x210 on=G02
2026-12-02 12:31:14 UTC  CROP  P23 P23_c01.jpg scan_box=799,1341,1178,1423 size=700x151 on=G04
2026-12-02 12:32:35 UTC  CROP  X02 X02_c01.jpg scan_box=1264,2094,1418,2145 size=700x232 on=G06
2026-12-02 12:32:35 UTC  CROP  P46 P46_c02.jpg scan_box=7,1531,379,1953 size=617x700 on=page.jpg
2026-12-02 12:33:20 UTC  READINGS  places=27 letters=52 seen_sha256=2ffa51fde3b6762e7a3fd50b3b21ba7e2b6741972253453757befb81baa6cab0
2026-12-02 12:35:22 UTC  CROP  P30 P30_c02.jpg scan_box=308,1784,400,1850 size=700x502 on=G05
2026-12-02 12:37:46 UTC  APPLY  places=27 changed=15 page_sha256=84d8049710a05a0a083f33852a7e61f4c02b019c721cd227d36f44d6b4a3060e answers_sha256=a9a0649ceb3db0de188441c3728ce6dd8b3a2ae43021cc30da781c2e4d3014bf unknown_commands=0
2026-12-02 12:37:47 UTC  DONE  all conditions hold
2026-12-02 13:01:46 UTC  DONE  all conditions hold
```
