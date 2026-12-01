# How the run worked: FIXS07_34_034

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS07_34_034

Page: cote 34, scan 34. Written by tools/done.py from out/progress.log, 2026-12-01 10:35:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PLAIN | 4 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:31:51 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=0
2026-12-01 10:32:29 UTC  CROP  P01 P01_c01.jpg scan_box=246,41,1112,156 size=700x93 on=page.jpg
2026-12-01 10:32:29 UTC  CROP  P02 P02_c01.jpg scan_box=1070,149,1372,280 size=700x304
2026-12-01 10:32:29 UTC  CROP  P02 P02_c02.jpg scan_box=1353,166,1646,282 size=700x277
2026-12-01 10:32:29 UTC  CROP  P03 P03_c01.jpg scan_box=319,318,892,400 size=700x100
2026-12-01 10:32:30 UTC  CROP  P04 P04_c01.jpg scan_box=309,390,597,462 size=700x175
2026-12-01 10:32:30 UTC  CROP  P05 P05_c01.jpg scan_box=646,383,1330,487 size=700x106
2026-12-01 10:32:30 UTC  CROP  P05 P05_c02.jpg scan_box=1273,382,1659,559 size=700x321
2026-12-01 10:32:30 UTC  CROP  P05 P05_c03.jpg scan_box=295,485,1601,596 size=700x59 on=page.jpg
2026-12-01 10:32:31 UTC  CROP  P05 P05_c04.jpg scan_box=766,538,1609,664 size=700x105 on=page.jpg
2026-12-01 10:32:31 UTC  CROP  P06 P06_c01.jpg scan_box=254,591,827,729 size=700x169 on=page.jpg
2026-12-01 10:32:31 UTC  CROP  P08 P08_c01.jpg scan_box=868,815,954,886 size=700x578
2026-12-01 10:32:31 UTC  CROP  P08 P08_c02.jpg scan_box=996,797,1207,868 size=700x236
2026-12-01 10:32:32 UTC  CROP  P09 P09_c01.jpg scan_box=328,910,892,997 size=700x108
2026-12-01 10:32:32 UTC  CROP  P10 P10_c01.jpg scan_box=915,914,1101,959 size=700x169
2026-12-01 10:32:32 UTC  CROP  P13 P13_c01.jpg scan_box=1233,1044,1537,1137 size=700x214
2026-12-01 10:32:32 UTC  CROP  P14 P14_c01.jpg scan_box=813,1333,1128,1400 size=700x149
2026-12-01 10:32:32 UTC  CROP  P15 P15_c01.jpg scan_box=1091,1283,1439,1353 size=700x141
2026-12-01 10:32:50 UTC  CROP  P01 P01_c02.jpg scan_box=246,45,702,152 size=700x164 on=page.jpg
2026-12-01 10:32:51 UTC  CROP  P01 P01_c03.jpg scan_box=675,41,1112,152 size=700x178 on=page.jpg
2026-12-01 10:32:51 UTC  CROP  P05 P05_c05.jpg scan_box=292,489,846,554 size=700x82 on=page.jpg
2026-12-01 10:32:51 UTC  CROP  P05 P05_c06.jpg scan_box=815,485,1427,554 size=700x79 on=page.jpg
2026-12-01 10:32:51 UTC  CROP  P05 P05_c07.jpg scan_box=311,531,823,641 size=700x150 on=page.jpg
2026-12-01 10:32:52 UTC  CROP  P05 P05_c08.jpg scan_box=800,527,1339,619 size=700x119 on=page.jpg
2026-12-01 10:32:52 UTC  CROP  P06 P06_c02.jpg scan_box=1320,580,1635,672 size=700x204 on=page.jpg
2026-12-01 10:32:52 UTC  CROP  P06 P06_c03.jpg scan_box=316,692,438,763 size=700x407
2026-12-01 10:32:52 UTC  CROP  P16 P16_c01.jpg scan_box=812,1698,1335,1830 size=700x177
2026-12-01 10:32:53 UTC  CROP  P16 P16_c02.jpg scan_box=848,1773,1299,1846 size=700x113
2026-12-01 10:32:53 UTC  CROP  P17 P17_c01.jpg scan_box=793,1866,926,1954 size=700x463
2026-12-01 10:32:53 UTC  CROP  P17 P17_c02.jpg scan_box=1131,1865,1328,1949 size=700x298
2026-12-01 10:32:53 UTC  CROP  P18 P18_c01.jpg scan_box=1271,2040,1453,2105 size=700x250
2026-12-01 10:32:54 UTC  CROP  P19 P19_c01.jpg scan_box=51,1711,386,1841 size=700x272 on=G05
2026-12-01 10:32:54 UTC  CROP  P20 P20_c01.jpg scan_box=1456,26,1666,133 size=700x357 on=page.jpg
2026-12-01 10:33:08 UTC  CROP  P18 P18_c02.jpg scan_box=1425,2037,1521,2096 size=700x430
2026-12-01 10:33:09 UTC  CROP  P19 P19_c02.jpg scan_box=62,1717,220,1829 size=700x496 on=G05
2026-12-01 10:33:09 UTC  CROP  P19 P19_c03.jpg scan_box=199,1716,379,1829 size=700x439 on=G05
2026-12-01 10:33:09 UTC  CROP  P20 P20_c02.jpg scan_box=0,2007,140,2140 size=700x665 on=page.jpg
2026-12-01 10:33:09 UTC  CROP  P12 P12_c01.jpg scan_box=1008,899,1413,1036 size=700x237
2026-12-01 10:33:09 UTC  CROP  P11 P11_c01.jpg scan_box=1040,901,1098,951 size=700x603
2026-12-01 10:33:10 UTC  CROP  P13 P13_c02.jpg scan_box=996,1043,1101,1115 size=700x480
2026-12-01 10:33:41 UTC  READINGS  places=20 letters=35 seen_sha256=285ae07d2832de5b06751d72440d848e88e4b48d5e1d08e4cf156ed993f1aa20
2026-12-01 10:34:19 UTC  CROP  P13 P13_c03.jpg scan_box=572,1067,792,1136 size=700x220
2026-12-01 10:34:19 UTC  CROP  P15 P15_c02.jpg scan_box=1319,1284,1450,1348 size=700x342
2026-12-01 10:34:20 UTC  CROP  P05 P05_c09.jpg scan_box=1014,317,1183,382 size=700x269
2026-12-01 10:35:01 UTC  APPLY  places=20 changed=7 page_sha256=7c64525c3687916ed7adff1d32f735af66ffe163fb1a37ae3926fe278196064f answers_sha256=d8349d7fa618ccf15e6a28a2165dbace66373e721d05a6246f83952bc704dff3 unknown_commands=0
2026-12-01 10:35:02 UTC  DONE  all conditions hold
```
