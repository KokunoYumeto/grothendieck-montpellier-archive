# How the run worked: Q69_09_69_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_09_69_087

Page: cote 69, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 13:36:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 3 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:26 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=23
2026-12-02 13:00:40 UTC  CROP  P01 P01_c01.jpg scan_box=182,55,458,145 size=700x228
2026-12-02 13:00:41 UTC  CROP  P01 P01_c02.jpg scan_box=164,165,469,278 size=700x259
2026-12-02 13:00:41 UTC  CROP  P02 P02_c01.jpg scan_box=863,94,1068,302 size=690x700
2026-12-02 13:00:41 UTC  CROP  P03 P03_c01.jpg scan_box=161,346,386,497 size=700x470
2026-12-02 13:00:41 UTC  CROP  P04 P04_c01.jpg scan_box=456,351,848,496 size=700x259
2026-12-02 13:00:42 UTC  CROP  P04 P04_c02.jpg scan_box=963,345,1233,465 size=700x311
2026-12-02 13:00:42 UTC  CROP  P06 P06_c01.jpg scan_box=249,674,394,780 size=700x512
2026-12-02 13:00:42 UTC  CROP  P07 P07_c01.jpg scan_box=508,649,767,757 size=700x292 on=G01
2026-12-02 13:00:42 UTC  CROP  P08 P08_c01.jpg scan_box=197,753,424,934 size=700x558
2026-12-02 13:00:43 UTC  CROP  P09 P09_c01.jpg scan_box=400,787,532,845 size=700x308
2026-12-02 13:00:43 UTC  CROP  P10 P10_c01.jpg scan_box=496,717,828,851 size=700x283
2026-12-02 13:00:43 UTC  CROP  P11 P11_c01.jpg scan_box=519,808,809,905 size=700x234
2026-12-02 13:00:43 UTC  CROP  P11 P11_c02.jpg scan_box=808,785,988,864 size=700x307
2026-12-02 13:00:44 UTC  CROP  P12 P12_c01.jpg scan_box=351,887,574,1094 size=700x650
2026-12-02 13:00:44 UTC  CROP  P13 P13_c01.jpg scan_box=633,920,984,1006 size=700x172
2026-12-02 13:00:44 UTC  CROP  P14 P14_c01.jpg scan_box=888,897,1052,982 size=700x363
2026-12-02 13:00:44 UTC  CROP  P15 P15_c01.jpg scan_box=624,1099,922,1201 size=700x240
2026-12-02 13:00:45 UTC  CROP  P16 P16_c01.jpg scan_box=200,1111,267,1176 size=700x679
2026-12-02 13:01:11 UTC  CROP  P17 P17_c01.jpg scan_box=148,1319,451,1472 size=700x353
2026-12-02 13:01:11 UTC  CROP  P17 P17_c02.jpg scan_box=215,1513,417,1572 size=700x204 on=G03
2026-12-02 13:01:11 UTC  CROP  P18 P18_c01.jpg scan_box=453,1188,550,1263 size=700x541 on=G03
2026-12-02 13:01:11 UTC  CROP  P19 P19_c01.jpg scan_box=598,1219,938,1276 size=700x117 on=G03
2026-12-02 13:01:12 UTC  CROP  P20 P20_c01.jpg scan_box=1234,1164,1450,1238 size=700x240
2026-12-02 13:01:12 UTC  CROP  P21 P21_c01.jpg scan_box=936,1255,1362,1343 size=700x145
2026-12-02 13:01:12 UTC  CROP  P22 P22_c01.jpg scan_box=1241,1231,1521,1283 size=700x130
2026-12-02 13:01:12 UTC  CROP  P23 P23_c01.jpg scan_box=1288,1354,1508,1442 size=700x280
2026-12-02 13:01:13 UTC  CROP  P23 P23_c02.jpg scan_box=786,1354,1071,1467 size=700x278
2026-12-02 13:01:13 UTC  CROP  P24 P24_c01.jpg scan_box=1290,1495,1514,1598 size=700x322
2026-12-02 13:01:13 UTC  CROP  P24 P24_c02.jpg scan_box=844,1616,1512,1693 size=700x81
2026-12-02 13:01:13 UTC  CROP  P25 P25_c01.jpg scan_box=188,1628,418,1924 size=544x700 on=page.jpg
2026-12-02 13:01:14 UTC  CROP  P25 P25_c02.jpg scan_box=205,1602,395,1754 size=700x560
2026-12-02 13:01:14 UTC  CROP  P26 P26_c01.jpg scan_box=1163,1922,1499,1986 size=700x133
2026-12-02 13:01:14 UTC  CROP  P26 P26_c02.jpg scan_box=1263,1988,1512,2062 size=700x208
2026-12-02 13:01:15 UTC  CROP  P26 P26_c03.jpg scan_box=952,2024,1065,2100 size=700x471
2026-12-02 13:01:45 UTC  CROP  P18 P18_c02.jpg scan_box=453,1513,503,1567 size=648x700 on=G03
2026-12-02 13:01:46 UTC  CROP  P20 P20_c02.jpg scan_box=581,1280,783,1332 size=700x180 on=G03
2026-12-02 13:01:46 UTC  CROP  P23 P23_c03.jpg scan_box=1078,1330,1332,1442 size=700x309
2026-12-02 13:01:46 UTC  CROP  P24 P24_c03.jpg scan_box=878,1650,1180,1704 size=700x125
2026-12-02 13:01:46 UTC  CROP  P25 P25_c03.jpg scan_box=147,1691,425,1950 size=700x652 on=page.jpg
2026-12-02 13:01:47 UTC  CROP  P26 P26_c04.jpg scan_box=247,1894,521,2161 size=700x682 on=page.jpg
2026-12-02 13:03:44 UTC  READINGS  places=25 letters=50 seen_sha256=119c3d33701478a88e16381f6e6afb1247da319fa7874da789e42a094b8055fe
2026-12-02 13:09:16 UTC  APPLY  places=25 changed=17 page_sha256=6cdef505161e8a0d89ab146d645937b9653c32729eac2a1595d6586c3e61b3f3 answers_sha256=cbcabd911773cfb79aac1d48dcd882d04da27c33d59c4e02fba41be60cb2f1f7 unknown_commands=0
2026-12-02 13:09:16 UTC  DONE  all conditions hold
2026-12-02 13:36:02 UTC  DONE  all conditions hold
```
