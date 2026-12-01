# How the run worked: FIXA19_161-2_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA19_161-2_025

Page: cote 161-2, scan 25. Written by tools/done.py from out/progress.log, 2026-12-01 11:58:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:34:23 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=28
2026-12-01 11:34:55 UTC  CROP  P01 P01_c01.jpg scan_box=952,158,1076,256 size=700x553
2026-12-01 11:34:55 UTC  CROP  P05 P05_c01.jpg scan_box=1169,241,1305,294 size=700x273
2026-12-01 11:34:55 UTC  CROP  P07 P07_c01.jpg scan_box=747,306,877,373 size=700x361
2026-12-01 11:34:55 UTC  CROP  P07 P07_c02.jpg scan_box=1058,295,1358,366 size=700x166
2026-12-01 11:34:55 UTC  CROP  P07 P07_c03.jpg scan_box=1140,344,1638,404 size=700x84
2026-12-01 11:34:55 UTC  CROP  P09 P09_c01.jpg scan_box=850,407,968,474 size=700x397
2026-12-01 11:34:55 UTC  CROP  P10 P10_c01.jpg scan_box=958,404,1047,466 size=700x488
2026-12-01 11:34:56 UTC  CROP  P12 P12_c01.jpg scan_box=1427,407,1498,462 size=700x542
2026-12-01 11:35:08 UTC  CROP  P07 P07_c04.jpg scan_box=1403,345,1604,395 size=700x174
2026-12-01 11:35:08 UTC  CROP  P13 P13_c01.jpg scan_box=746,468,1042,591 size=700x291
2026-12-01 11:35:08 UTC  CROP  P13 P13_c02.jpg scan_box=1184,452,1347,525 size=700x313
2026-12-01 11:35:08 UTC  CROP  P16 P16_c01.jpg scan_box=427,705,669,854 size=700x431
2026-12-01 11:35:08 UTC  CROP  P16 P16_c02.jpg scan_box=487,832,663,976 size=700x573
2026-12-01 11:35:08 UTC  CROP  P17 P17_c01.jpg scan_box=664,706,933,915 size=700x544
2026-12-01 11:35:09 UTC  CROP  P17 P17_c02.jpg scan_box=680,888,972,1062 size=700x417
2026-12-01 11:35:09 UTC  CROP  P18 P18_c01.jpg scan_box=1078,693,1523,932 size=700x376
2026-12-01 11:35:26 UTC  CROP  P18 P18_c02.jpg scan_box=1386,944,1711,1135 size=700x411
2026-12-01 11:35:26 UTC  CROP  P18 P18_c03.jpg scan_box=1440,1053,1703,1209 size=700x415 on=G04
2026-12-01 11:35:26 UTC  CROP  P19 P19_c01.jpg scan_box=234,936,316,991 size=700x470
2026-12-01 11:35:27 UTC  CROP  P20 P20_c01.jpg scan_box=368,935,459,998 size=700x485
2026-12-01 11:35:27 UTC  CROP  P23 P23_c01.jpg scan_box=251,1102,335,1169 size=700x558
2026-12-01 11:35:27 UTC  CROP  P24 P24_c01.jpg scan_box=90,1148,212,1241 size=700x534
2026-12-01 11:35:27 UTC  CROP  P25 P25_c01.jpg scan_box=315,1152,416,1237 size=700x589
2026-12-01 11:35:27 UTC  CROP  P26 P26_c01.jpg scan_box=108,1228,608,1331 size=700x144
2026-12-01 11:35:46 UTC  CROP  P27 P27_c01.jpg scan_box=412,1394,1074,1476 size=700x87
2026-12-01 11:35:46 UTC  CROP  P27 P27_c02.jpg scan_box=589,1471,959,1550 size=700x149
2026-12-01 11:35:46 UTC  CROP  P27 P27_c03.jpg scan_box=699,1479,1318,1550 size=700x80
2026-12-01 11:35:47 UTC  CROP  P28 P28_c01.jpg scan_box=844,1767,1352,1897 size=700x179
2026-12-01 11:35:47 UTC  CROP  P28 P28_c02.jpg scan_box=315,1867,446,1989 size=700x652
2026-12-01 11:35:47 UTC  CROP  P28 P28_c03.jpg scan_box=589,2073,1073,2169 size=700x139
2026-12-01 11:35:47 UTC  CROP  P29 P29_c01.jpg scan_box=11,1357,241,1771 size=389x700 on=G05
2026-12-01 11:35:47 UTC  CROP  P29 P29_c02.jpg scan_box=11,1674,130,2105 size=193x700 on=G06
2026-12-01 11:38:21 UTC  CROP  P30 P30_c01.jpg scan_box=15,1366,229,1702 size=446x700 on=G05
2026-12-01 11:38:21 UTC  CROP  P30 P30_c02.jpg scan_box=13,1703,128,1938 size=343x700 on=G05
2026-12-01 11:38:21 UTC  CROP  P30 P30_c03.jpg scan_box=11,1676,118,2115 size=171x700 on=G06
2026-12-01 11:38:21 UTC  CROP  P30 P30_c04.jpg scan_box=1436,990,1708,1209 size=700x564 on=G04
2026-12-01 11:39:28 UTC  READINGS  places=30 letters=55 seen_sha256=c85a183e4324e7c9e9443ee96fd80d987bfb3eefa6260ab89a66b42ab251dc1c
2026-12-01 11:40:13 UTC  CROP  P29 P29_c03.jpg scan_box=47,1410,228,1543 size=700x514 on=G05
2026-12-01 11:40:13 UTC  CROP  P29 P29_c04.jpg scan_box=47,1543,228,1689 size=700x565 on=G05
2026-12-01 11:40:13 UTC  CROP  P24 P24_c02.jpg scan_box=632,150,802,194 size=700x181 on=G01
2026-12-01 11:40:13 UTC  CROP  P28 P28_c04.jpg scan_box=760,1765,827,1815 size=700x522 on=G05
2026-12-01 11:40:13 UTC  CROP  P28 P28_c05.jpg scan_box=963,1765,1083,1816 size=700x298 on=G05
2026-12-01 11:42:12 UTC  APPLY  places=30 changed=11 page_sha256=fb7f6c9982487a71cd6f8b95bafe7113f4542cedbcdd30fb61ad8255fc9f6476 answers_sha256=2535d532743e0a14a5ac579fc2ee35d97a3ce0c0d9f36eb15f43c39250908ff3 unknown_commands=0
2026-12-01 11:42:52 UTC  APPLY  places=30 changed=12 page_sha256=99784e23081429abb904ec4ec7224fa9c258889a9c500d3f5929ac6efa8ac520 answers_sha256=de06a2352c8bc2289744e3a5175f6e285e84732911a970915d169f062a77795d unknown_commands=0
2026-12-01 11:43:19 UTC  DONE  all conditions hold
2026-12-01 11:53:05 UTC  DONE  all conditions hold
2026-12-01 11:58:14 UTC  DONE  all conditions hold
```
