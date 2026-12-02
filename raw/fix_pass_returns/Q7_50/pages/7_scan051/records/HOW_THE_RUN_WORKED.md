# How the run worked: Q7_50_7_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_50_7_051

Page: cote 7, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:59 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=33
2026-12-02 11:46:44 UTC  CROP  P01 P01_c01.jpg scan_box=1373,73,1466,133 size=700x452
2026-12-02 11:46:44 UTC  CROP  P02 P02_c01.jpg scan_box=1435,142,1533,216 size=700x529
2026-12-02 11:46:44 UTC  CROP  P03 P03_c01.jpg scan_box=943,296,1070,373 size=700x424
2026-12-02 11:46:45 UTC  CROP  P05 P05_c01.jpg scan_box=414,389,555,460 size=700x352
2026-12-02 11:46:45 UTC  CROP  P06 P06_c01.jpg scan_box=1154,356,1413,453 size=700x262
2026-12-02 11:46:45 UTC  CROP  P07 P07_c01.jpg scan_box=424,557,584,654 size=700x424
2026-12-02 11:46:45 UTC  CROP  P07 P07_c02.jpg scan_box=580,556,769,658 size=700x378
2026-12-02 11:46:45 UTC  CROP  P08 P08_c01.jpg scan_box=1119,550,1457,669 size=700x246
2026-12-02 11:46:46 UTC  CROP  P09 P09_c01.jpg scan_box=1160,677,1283,761 size=700x478
2026-12-02 11:46:46 UTC  CROP  P10 P10_c01.jpg scan_box=505,938,633,1024 size=700x470
2026-12-02 11:46:46 UTC  CROP  P11 P11_c01.jpg scan_box=632,1084,1085,1186 size=700x158
2026-12-02 11:46:46 UTC  CROP  P12 P12_c01.jpg scan_box=986,1294,1101,1369 size=700x457
2026-12-02 11:46:46 UTC  CROP  P13 P13_c01.jpg scan_box=1468,1248,1669,1351 size=700x359
2026-12-02 11:46:47 UTC  CROP  P13 P13_c02.jpg scan_box=266,1381,420,1472 size=700x414
2026-12-02 11:46:47 UTC  CROP  P15 P15_c01.jpg scan_box=1038,1358,1130,1443 size=700x647
2026-12-02 11:46:47 UTC  CROP  P16 P16_c01.jpg scan_box=647,1463,731,1528 size=700x542
2026-12-02 11:46:47 UTC  CROP  P18 P18_c01.jpg scan_box=1036,1518,1140,1638 size=607x700
2026-12-02 11:46:48 UTC  CROP  P18 P18_c02.jpg scan_box=1118,1522,1331,1630 size=700x355
2026-12-02 11:46:48 UTC  CROP  P19 P19_c01.jpg scan_box=1363,1552,1456,1611 size=700x444
2026-12-02 11:46:48 UTC  CROP  P21 P21_c01.jpg scan_box=797,1647,922,1708 size=700x342
2026-12-02 11:46:49 UTC  CROP  P23 P23_c01.jpg scan_box=1288,1665,1667,1788 size=700x227
2026-12-02 11:46:49 UTC  CROP  P24 P24_c01.jpg scan_box=376,1821,711,1937 size=700x242
2026-12-02 11:46:49 UTC  CROP  P24 P24_c02.jpg scan_box=708,1808,1072,1926 size=700x227
2026-12-02 11:46:49 UTC  CROP  P26 P26_c01.jpg scan_box=632,2051,987,2107 size=700x110
2026-12-02 11:46:49 UTC  CROP  P29 P29_c01.jpg scan_box=635,2089,816,2154 size=700x251
2026-12-02 11:46:50 UTC  CROP  P30 P30_c01.jpg scan_box=849,2085,922,2145 size=700x575
2026-12-02 11:46:50 UTC  CROP  P31 P31_c01.jpg scan_box=978,2078,1208,2154 size=700x231
2026-12-02 11:46:50 UTC  CROP  P33 P33_c01.jpg scan_box=1356,2067,1614,2143 size=700x206
2026-12-02 11:49:08 UTC  READINGS  places=28 letters=56 seen_sha256=83f1123b3a97d908ecca8ef99a6af44fbd067be9816604dc8e8feaf9e682a1f6
2026-12-02 11:51:56 UTC  CROP  P09 P09_c02.jpg scan_box=867,674,1134,755 size=700x212
2026-12-02 11:51:57 UTC  CROP  P24 P24_c03.jpg scan_box=702,1849,770,1916 size=700x690
2026-12-02 11:51:57 UTC  CROP  P28 P28_c01.jpg scan_box=506,2094,607,2149 size=700x381
2026-12-02 11:51:57 UTC  CROP  X01 X01_c01.jpg scan_box=1440,153,1535,213 size=700x442 on=G01
2026-12-02 11:51:57 UTC  CROP  X02 X02_c01.jpg scan_box=1021,1441,1277,1541 size=700x273 on=G04
2026-12-02 11:53:54 UTC  CROP  P04 P04_c01.jpg scan_box=1087,289,1192,363 size=700x493
2026-12-02 11:56:42 UTC  APPLY  places=28 changed=16 page_sha256=cdafa44f5500cf884844373bd6b3424ad6a947d3aff9458ad676e5d21a9a96d7 answers_sha256=58cedc4785dadc8f247cf51351bacd838a32d2ec3f66a56d5c0ff386e0907bdd unknown_commands=0
2026-12-02 11:56:43 UTC  DONE  all conditions hold
2026-12-02 11:59:05 UTC  DONE  all conditions hold
```
