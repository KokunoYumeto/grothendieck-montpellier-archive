# How the run worked: Q64_27_64_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_27_64_091

Page: cote 64, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:38 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-03 15:12:34 UTC  CROP  P01 P01_c01.jpg scan_box=477,87,652,179 size=700x368
2026-12-03 15:12:34 UTC  CROP  P02 P02_c01.jpg scan_box=1442,182,1541,283 size=686x700
2026-12-03 15:12:34 UTC  CROP  P03 P03_c01.jpg scan_box=314,300,437,378 size=700x444
2026-12-03 15:12:34 UTC  CROP  P04 P04_c01.jpg scan_box=1487,292,1641,352 size=700x273
2026-12-03 15:12:35 UTC  CROP  P04 P04_c02.jpg scan_box=369,357,671,460 size=700x239
2026-12-03 15:12:35 UTC  CROP  P06 P06_c01.jpg scan_box=421,544,733,644 size=700x224
2026-12-03 15:12:35 UTC  CROP  P07 P07_c01.jpg scan_box=1354,483,1560,590 size=700x364
2026-12-03 15:12:35 UTC  CROP  P10 P10_c01.jpg scan_box=1001,845,1346,976 size=700x266
2026-12-03 15:12:36 UTC  CROP  P11 P11_c01.jpg scan_box=504,1071,782,1177 size=700x267
2026-12-03 15:12:36 UTC  CROP  P13 P13_c01.jpg scan_box=846,1600,1135,1754 size=700x373
2026-12-03 15:12:36 UTC  CROP  P14 P14_c01.jpg scan_box=1346,1604,1654,1764 size=700x364
2026-12-03 15:12:36 UTC  CROP  P15 P15_c01.jpg scan_box=698,1902,866,2018 size=700x483
2026-12-03 15:12:37 UTC  CROP  P17 P17_c01.jpg scan_box=687,1999,882,2081 size=700x294
2026-12-03 15:12:37 UTC  CROP  P18 P18_c01.jpg scan_box=784,2063,869,2167 size=572x700
2026-12-03 15:12:37 UTC  CROP  P19 P19_c01.jpg scan_box=1400,2002,1512,2121 size=659x700
2026-12-03 15:12:37 UTC  CROP  P20 P20_c01.jpg scan_box=1316,2213,1628,2338 size=700x280
2026-12-03 15:13:25 UTC  CROP  P20 P20_c02.jpg scan_box=1416,2245,1494,2339 size=581x700
2026-12-03 15:14:39 UTC  READINGS  places=15 letters=24 seen_sha256=944234d16446ce70de0900dad0db9ad990703bb55ea12bed21c3fc91d2db00f9
2026-12-03 15:15:55 UTC  CROP  P10 P10_c02.jpg scan_box=887,912,1155,1007 size=700x248
2026-12-03 15:15:56 UTC  CROP  P14 P14_c02.jpg scan_box=1444,1609,1642,1688 size=700x279
2026-12-03 15:15:56 UTC  CROP  P20 P20_c03.jpg scan_box=1116,2223,1357,2354 size=700x380
2026-12-03 15:17:53 UTC  APPLY  places=15 changed=11 page_sha256=6d693f01d15e9531e0d62556798a085cc48c60f76637619bda34f9be4dc93300 answers_sha256=92752767e59c2f10ab759fc1d79529be6a6d8f60b6822e40af67915b08773282 unknown_commands=0
2026-12-03 15:17:53 UTC  DONE  all conditions hold
```
