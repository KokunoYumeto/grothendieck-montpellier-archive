# How the run worked: Q100_07_100_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_07_100_043

Page: cote 100, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 11 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: P39 (none (G04 x0.65)).

## The log

```
2026-12-02 08:42:39 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=42
2026-12-02 08:44:15 UTC  CROP  P02 P02_c01.jpg scan_box=1067,83,1204,153 size=700x358
2026-12-02 08:44:15 UTC  CROP  P03 P03_c01.jpg scan_box=295,178,408,262 size=700x520
2026-12-02 08:44:15 UTC  CROP  P04 P04_c01.jpg scan_box=1125,135,1669,246 size=700x143
2026-12-02 08:44:15 UTC  CROP  P05 P05_c01.jpg scan_box=290,274,383,345 size=700x534
2026-12-02 08:44:16 UTC  CROP  P06 P06_c01.jpg scan_box=394,249,688,337 size=700x210
2026-12-02 08:44:16 UTC  CROP  P07 P07_c01.jpg scan_box=702,353,827,409 size=700x314
2026-12-02 08:44:16 UTC  CROP  P08 P08_c01.jpg scan_box=1391,320,1664,400 size=700x205
2026-12-02 08:44:16 UTC  CROP  P10 P10_c01.jpg scan_box=865,572,1039,642 size=700x282
2026-12-02 08:44:16 UTC  CROP  P11 P11_c01.jpg scan_box=1162,491,1677,633 size=700x193
2026-12-02 08:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=263,682,445,786 size=700x400
2026-12-02 08:44:16 UTC  CROP  P13 P13_c01.jpg scan_box=493,686,586,763 size=700x580
2026-12-02 08:44:17 UTC  CROP  P17 P17_c01.jpg scan_box=784,933,915,998 size=700x347
2026-12-02 08:44:17 UTC  CROP  P18 P18_c01.jpg scan_box=1406,912,1664,1005 size=700x252
2026-12-02 08:44:17 UTC  CROP  P19 P19_c01.jpg scan_box=365,1074,967,1163 size=700x103
2026-12-02 08:44:17 UTC  CROP  P21 P21_c01.jpg scan_box=1385,1140,1576,1218 size=700x286
2026-12-02 08:44:17 UTC  CROP  P23 P23_c01.jpg scan_box=1082,1315,1266,1386 size=700x270
2026-12-02 08:44:17 UTC  CROP  P24 P24_c01.jpg scan_box=1519,1283,1606,1363 size=700x644
2026-12-02 08:44:17 UTC  CROP  P25 P25_c01.jpg scan_box=413,1427,505,1501 size=700x563
2026-12-02 08:44:18 UTC  CROP  P26 P26_c01.jpg scan_box=269,1462,438,1567 size=700x435
2026-12-02 08:44:18 UTC  CROP  P27 P27_c01.jpg scan_box=533,1456,657,1555 size=700x559
2026-12-02 08:44:18 UTC  CROP  P28 P28_c01.jpg scan_box=323,1567,420,1650 size=700x599
2026-12-02 08:44:18 UTC  CROP  P29 P29_c01.jpg scan_box=713,1619,890,1685 size=700x261
2026-12-02 08:44:18 UTC  CROP  P30 P30_c01.jpg scan_box=1176,1587,1274,1659 size=700x514
2026-12-02 08:44:18 UTC  CROP  P31 P31_c01.jpg scan_box=705,1639,1294,1730 size=700x108
2026-12-02 08:44:18 UTC  CROP  P33 P33_c01.jpg scan_box=1078,1746,1178,1805 size=700x413
2026-12-02 08:44:19 UTC  CROP  P36 P36_c01.jpg scan_box=476,1830,654,1890 size=700x236
2026-12-02 08:44:19 UTC  CROP  P37 P37_c01.jpg scan_box=1108,1778,1651,1854 size=700x98
2026-12-02 08:44:19 UTC  CROP  P44 P44_c01.jpg scan_box=39,1715,325,1893 size=700x436 on=G04
2026-12-02 08:44:19 UTC  CROP  P45 P45_c01.jpg scan_box=328,77,404,129 size=700x479 on=G01
2026-12-02 08:44:19 UTC  CROP  P46 P46_c01.jpg scan_box=9,2084,98,2147 size=700x496 on=G04
2026-12-02 08:46:50 UTC  READINGS  places=33 letters=65 seen_sha256=7de89ba5c4fab02cff3fdde96ce73267e9a66ca26573ac6cbb5d37cd5c413db9
2026-12-02 08:49:25 UTC  CROP  P45 P45_c02.jpg scan_box=114,179,190,267 size=605x700 on=page.jpg
2026-12-02 08:49:25 UTC  CROP  P46 P46_c02.jpg scan_box=41,1722,348,1939 size=700x495 on=G04
2026-12-02 08:49:25 UTC  CROP  P29 P29_c02.jpg scan_box=589,1592,1285,1701 size=700x110
2026-12-02 08:49:25 UTC  CROP  X01 X01_c01.jpg scan_box=1166,561,1629,640 size=700x119 on=G02
2026-12-02 08:53:39 UTC  APPLY  places=33 changed=13 page_sha256=5d911a8faee608f2e800ba8ac5f54c394c5de15a1aa14c71cae55ba9f64baf8c answers_sha256=79a7e26981f934876846ca0ced30ea87a95f0e63bfe616365a743e694d51c17c unknown_commands=0
2026-12-02 08:53:39 UTC  DONE  all conditions hold
2026-12-02 09:08:33 UTC  DONE  all conditions hold
```
