# How the run worked: Q23_03_23_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_03_23_029

Page: cote 23, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:15:39 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=23
2026-12-02 12:17:18 UTC  CROP  P01 P01_c01.jpg scan_box=108,256,164,315 size=664x700
2026-12-02 12:17:19 UTC  CROP  P02 P02_c01.jpg scan_box=212,220,355,318 size=700x480
2026-12-02 12:17:19 UTC  CROP  P02 P02_c02.jpg scan_box=614,597,756,691 size=700x463
2026-12-02 12:17:19 UTC  CROP  P05 P05_c01.jpg scan_box=1235,258,1682,346 size=700x138
2026-12-02 12:17:19 UTC  CROP  P06 P06_c01.jpg scan_box=1304,408,1535,481 size=700x221
2026-12-02 12:17:19 UTC  CROP  P07 P07_c01.jpg scan_box=1046,458,1148,515 size=700x391
2026-12-02 12:17:19 UTC  CROP  P08 P08_c01.jpg scan_box=1225,472,1570,529 size=700x116
2026-12-02 12:17:20 UTC  CROP  P09 P09_c01.jpg scan_box=1169,503,1456,568 size=700x159
2026-12-02 12:17:20 UTC  CROP  P10 P10_c01.jpg scan_box=1532,509,1659,556 size=700x259
2026-12-02 12:17:20 UTC  CROP  P11 P11_c01.jpg scan_box=842,527,1217,609 size=700x153
2026-12-02 12:17:20 UTC  CROP  P12 P12_c01.jpg scan_box=746,955,1158,1009 size=700x92
2026-12-02 12:17:20 UTC  CROP  P13 P13_c01.jpg scan_box=327,1021,549,1117 size=700x303
2026-12-02 12:17:20 UTC  CROP  P14 P14_c01.jpg scan_box=441,1175,549,1228 size=700x344
2026-12-02 12:17:21 UTC  CROP  P15 P15_c01.jpg scan_box=1042,1130,1201,1232 size=700x449
2026-12-02 12:17:21 UTC  CROP  P16 P16_c01.jpg scan_box=359,1397,837,1524 size=700x186 on=page.jpg
2026-12-02 12:17:21 UTC  CROP  P17 P17_c01.jpg scan_box=1169,1449,1248,1511 size=700x549
2026-12-02 12:17:21 UTC  CROP  P18 P18_c01.jpg scan_box=1348,1584,1502,1685 size=700x459
2026-12-02 12:17:21 UTC  CROP  P19 P19_c01.jpg scan_box=61,1782,308,1889 size=700x303
2026-12-02 12:17:21 UTC  CROP  P19 P19_c02.jpg scan_box=234,1922,394,1987 size=700x284
2026-12-02 12:17:22 UTC  CROP  P20 P20_c01.jpg scan_box=931,1788,1243,1870 size=700x184
2026-12-02 12:17:22 UTC  CROP  P21 P21_c01.jpg scan_box=1248,1776,1528,1884 size=700x270
2026-12-02 12:17:22 UTC  CROP  P23 P23_c01.jpg scan_box=1155,1920,1580,2000 size=700x132
2026-12-02 12:18:54 UTC  CROP  P19 P19_c03.jpg scan_box=329,1781,577,1880 size=700x279
2026-12-02 12:18:54 UTC  CROP  P23 P23_c02.jpg scan_box=1157,1921,1228,1990 size=700x680
2026-12-02 12:18:54 UTC  CROP  P02 P02_c03.jpg scan_box=76,367,159,443 size=700x641
2026-12-02 12:19:36 UTC  READINGS  places=20 letters=38 seen_sha256=1928a65318ab8fa6c177ae8632a4532b786bdd952663d3a8c8b693b63fae6919
2026-12-02 12:20:22 UTC  CROP  P09 P09_c02.jpg scan_box=1361,507,1435,562 size=700x520
2026-12-02 12:20:23 UTC  CROP  P10 P10_c02.jpg scan_box=1550,515,1655,556 size=700x273
2026-12-02 12:22:28 UTC  APPLY  places=20 changed=9 page_sha256=2b3ebcd20ee113ef7d329da3ff010ce8dae9e8f81b819d450ca173d114a95be0 answers_sha256=b93963898c0b5c99a2d9093b032a2abf4b87e2e5fd2ca682ca8cdfd7d1dae15b unknown_commands=0
2026-12-02 12:22:28 UTC  DONE  all conditions hold
2026-12-02 12:42:47 UTC  APPLY  places=20 changed=9 page_sha256=2b3ebcd20ee113ef7d329da3ff010ce8dae9e8f81b819d450ca173d114a95be0 answers_sha256=accdd2c6199846dfc067e2b01d5baf0783760d6c49f80cd0f599fd77d7ca2972 unknown_commands=0
2026-12-02 12:42:47 UTC  DONE  all conditions hold
2026-12-02 12:44:04 UTC  DONE  all conditions hold
```
