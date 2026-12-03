# How the run worked: Q57_33_57_237

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_33_57_237

Page: cote 57, scan 237. Written by tools/done.py from out/progress.log, 2026-12-03 12:11:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:04:52 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=24
2026-12-03 12:06:13 UTC  CROP  P01 P01_c01.jpg scan_box=372,58,497,129 size=700x398
2026-12-03 12:06:13 UTC  CROP  P05 P05_c01.jpg scan_box=1383,501,1613,598 size=700x295 on=G02
2026-12-03 12:06:13 UTC  CROP  P06 P06_c01.jpg scan_box=968,738,1432,806 size=700x103
2026-12-03 12:06:13 UTC  CROP  P07 P07_c01.jpg scan_box=1219,687,1413,782 size=700x343
2026-12-03 12:06:14 UTC  CROP  P08 P08_c01.jpg scan_box=1421,773,1656,816 size=700x128
2026-12-03 12:06:14 UTC  CROP  P09 P09_c01.jpg scan_box=610,820,712,874 size=700x371
2026-12-03 12:06:14 UTC  CROP  P10 P10_c01.jpg scan_box=732,805,978,855 size=700x142
2026-12-03 12:06:14 UTC  CROP  P11 P11_c01.jpg scan_box=1229,809,1477,864 size=700x155
2026-12-03 12:06:14 UTC  CROP  P12 P12_c01.jpg scan_box=378,913,693,990 size=700x171
2026-12-03 12:06:14 UTC  CROP  P13 P13_c01.jpg scan_box=805,918,905,970 size=700x364
2026-12-03 12:06:14 UTC  CROP  P14 P14_c01.jpg scan_box=395,1023,1022,1095 size=700x80
2026-12-03 12:06:15 UTC  CROP  P15 P15_c01.jpg scan_box=474,1109,704,1168 size=700x180
2026-12-03 12:06:15 UTC  CROP  P16 P16_c01.jpg scan_box=388,1160,897,1205 size=700x62
2026-12-03 12:06:15 UTC  CROP  P17 P17_c01.jpg scan_box=893,1187,1468,1231 size=700x54
2026-12-03 12:06:15 UTC  CROP  P17 P17_c02.jpg scan_box=410,1257,680,1300 size=700x111
2026-12-03 12:06:15 UTC  CROP  P18 P18_c01.jpg scan_box=418,1413,927,1516 size=700x142
2026-12-03 12:06:15 UTC  CROP  P19 P19_c01.jpg scan_box=1248,1234,1519,1311 size=700x199 on=G03
2026-12-03 12:06:15 UTC  CROP  P20 P20_c01.jpg scan_box=1195,1419,1441,1489 size=700x199
2026-12-03 12:06:16 UTC  CROP  P21 P21_c01.jpg scan_box=689,1541,1122,1600 size=700x95
2026-12-03 12:06:16 UTC  CROP  P22 P22_c01.jpg scan_box=1137,1485,1643,1603 size=700x163
2026-12-03 12:06:16 UTC  CROP  P23 P23_c01.jpg scan_box=852,1753,1239,1809 size=700x101
2026-12-03 12:06:16 UTC  CROP  P26 P26_c01.jpg scan_box=1361,589,1462,676 size=700x603 on=G02
2026-12-03 12:07:33 UTC  READINGS  places=21 letters=40 seen_sha256=edba786c7a2e22807ef6043b44b88373845eb04368f86745ff36ded26c24dbe7
2026-12-03 12:09:19 UTC  CROP  P07 P07_c02.jpg scan_box=1460,699,1540,772 size=700x639
2026-12-03 12:09:19 UTC  CROP  X01 X01_c01.jpg scan_box=1227,1275,1456,1395 size=700x367 on=G04
2026-12-03 12:11:41 UTC  APPLY  places=21 changed=10 page_sha256=58a9f133e78cdac672e0fe08a7199a7858d3e35886c3181eb024d306d4158749 answers_sha256=fa2b805ddadf0fe8e2c6af5f5d288bdea1d23a9be9c336deb11b2815d789f9e9 unknown_commands=0
2026-12-03 12:11:41 UTC  DONE  all conditions hold
```
