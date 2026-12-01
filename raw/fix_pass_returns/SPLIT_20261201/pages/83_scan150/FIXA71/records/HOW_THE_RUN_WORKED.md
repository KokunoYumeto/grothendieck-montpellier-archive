# How the run worked: FIXA71_83_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_150

Page: cote 83, scan 150. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:23:00 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=16
2026-12-01 15:23:21 UTC  CROP  P01 P01_c01.jpg scan_box=423,363,533,455 size=700x585
2026-12-01 15:23:21 UTC  CROP  P02 P02_c01.jpg scan_box=794,334,1182,427 size=700x168
2026-12-01 15:23:22 UTC  CROP  P02 P02_c02.jpg scan_box=1150,338,1653,431 size=700x129
2026-12-01 15:23:22 UTC  CROP  P04 P04_c01.jpg scan_box=1361,393,1594,475 size=700x246
2026-12-01 15:23:23 UTC  CROP  P05 P05_c01.jpg scan_box=610,459,742,552 size=700x493
2026-12-01 15:23:24 UTC  CROP  P06 P06_c01.jpg scan_box=986,462,1257,558 size=700x248
2026-12-01 15:23:25 UTC  CROP  P07 P07_c01.jpg scan_box=931,552,1370,645 size=700x148
2026-12-01 15:23:26 UTC  CROP  P08 P08_c01.jpg scan_box=231,627,557,716 size=700x191
2026-12-01 15:23:27 UTC  CROP  P09 P09_c01.jpg scan_box=1409,696,1599,778 size=700x302
2026-12-01 15:23:28 UTC  CROP  P10 P10_c01.jpg scan_box=599,857,1025,944 size=700x143
2026-12-01 15:23:29 UTC  CROP  P12 P12_c01.jpg scan_box=323,1293,537,1378 size=700x278
2026-12-01 15:23:29 UTC  CROP  P14 P14_c01.jpg scan_box=453,1439,775,1525 size=700x187
2026-12-01 15:23:46 UTC  CROP  P17 P17_c01.jpg scan_box=1225,1607,1461,1697 size=700x267
2026-12-01 15:23:47 UTC  CROP  P18 P18_c01.jpg scan_box=645,1734,855,1801 size=700x223
2026-12-01 15:23:48 UTC  CROP  P19 P19_c01.jpg scan_box=646,2004,846,2088 size=700x294
2026-12-01 15:23:49 UTC  CROP  P21 P21_c01.jpg scan_box=1199,2264,1533,2336 size=700x151
2026-12-01 15:23:50 UTC  CROP  P23 P23_c01.jpg scan_box=1188,2305,1587,2349 size=700x77
2026-12-01 15:23:50 UTC  CROP  P24 P24_c01.jpg scan_box=6,324,231,653 size=479x700 on=G01
2026-12-01 15:23:50 UTC  CROP  P25 P25_c01.jpg scan_box=1173,806,1589,918 size=700x188 on=G02
2026-12-01 15:23:51 UTC  CROP  P09 P09_c02.jpg scan_box=1475,694,1548,777 size=616x700
2026-12-01 15:23:51 UTC  CROP  P02 P02_c03.jpg scan_box=999,332,1201,415 size=700x288
2026-12-01 15:23:52 UTC  CROP  P14 P14_c02.jpg scan_box=428,1413,571,1528 size=700x563
2026-12-01 15:23:53 UTC  CROP  P17 P17_c02.jpg scan_box=1220,1602,1325,1696 size=700x627
2026-12-01 15:24:15 UTC  CROP  P24 P24_c02.jpg scan_box=7,286,302,647 size=572x700 on=G01
2026-12-01 15:24:15 UTC  CROP  P25 P25_c02.jpg scan_box=1203,27,1622,171 size=700x241 on=page.jpg
2026-12-01 15:24:16 UTC  CROP  P21 P21_c02.jpg scan_box=1274,2271,1546,2326 size=700x142
2026-12-01 15:24:17 UTC  CROP  P09 P09_c03.jpg scan_box=1416,683,1636,780 size=700x309 on=G01
2026-12-01 15:25:07 UTC  READINGS  places=18 letters=29 seen_sha256=250f15918def7e21eb46d25ccfd4d7ec233c0fe7224972633903d2c51fc9030f
2026-12-01 15:26:19 UTC  CROP  P06 P06_c02.jpg scan_box=1142,473,1245,547 size=700x503
2026-12-01 15:26:20 UTC  CROP  P09 P09_c04.jpg scan_box=1481,712,1528,773 size=539x700 on=G02
2026-12-01 15:26:21 UTC  CROP  P12 P12_c02.jpg scan_box=323,1310,712,1420 size=700x198 on=G03
2026-12-01 15:26:21 UTC  CROP  P10 P10_c02.jpg scan_box=877,857,1025,933 size=700x359
2026-12-01 15:26:22 UTC  CROP  P24 P24_c03.jpg scan_box=6,385,166,603 size=514x700 on=G01
2026-12-01 15:27:26 UTC  APPLY  places=18 changed=3 page_sha256=e0ef70cc3602a9e73fa1de8138816bc2e3ab06d65e7f0885ba2bde008e4bfecd answers_sha256=7a0020f48c240d4e08c80229337aed7af8607e5c52881a314788b6dec388a0fb unknown_commands=0
2026-12-01 15:27:27 UTC  DONE  all conditions hold
2026-12-01 15:31:40 UTC  DONE  all conditions hold
```
