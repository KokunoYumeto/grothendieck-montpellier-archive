# How the run worked: Q93_10_93_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_10_93_193

Page: cote 93, scan 193. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:28 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=36
2026-12-02 08:27:50 UTC  CROP  P01 P01_c01.jpg scan_box=369,78,984,150 size=700x82
2026-12-02 08:27:51 UTC  CROP  P02 P02_c01.jpg scan_box=991,79,1533,163 size=700x108
2026-12-02 08:27:51 UTC  CROP  P03 P03_c01.jpg scan_box=650,250,874,316 size=700x206
2026-12-02 08:27:51 UTC  CROP  P05 P05_c01.jpg scan_box=1337,336,1526,396 size=700x222
2026-12-02 08:27:51 UTC  CROP  P06 P06_c01.jpg scan_box=1347,501,1482,569 size=700x353
2026-12-02 08:27:51 UTC  CROP  P08 P08_c01.jpg scan_box=502,667,653,733 size=700x306
2026-12-02 08:27:52 UTC  CROP  P08 P08_c02.jpg scan_box=644,667,818,720 size=700x213
2026-12-02 08:27:52 UTC  CROP  P10 P10_c01.jpg scan_box=285,819,370,877 size=700x478
2026-12-02 08:27:52 UTC  CROP  P11 P11_c01.jpg scan_box=1438,752,1584,812 size=700x288
2026-12-02 08:27:52 UTC  CROP  P12 P12_c01.jpg scan_box=284,927,1497,1128 size=700x116
2026-12-02 08:27:52 UTC  CROP  P13 P13_c01.jpg scan_box=294,1224,381,1307 size=700x668
2026-12-02 08:27:52 UTC  CROP  P15 P15_c01.jpg scan_box=1042,1157,1197,1236 size=700x357
2026-12-02 08:27:53 UTC  CROP  P16 P16_c01.jpg scan_box=1496,1147,1624,1232 size=700x465
2026-12-02 08:27:53 UTC  CROP  P17 P17_c01.jpg scan_box=1220,1248,1300,1326 size=700x682
2026-12-02 08:27:53 UTC  CROP  P18 P18_c01.jpg scan_box=418,1384,511,1445 size=700x459
2026-12-02 08:27:53 UTC  CROP  P19 P19_c01.jpg scan_box=1176,1330,1411,1394 size=700x191
2026-12-02 08:27:53 UTC  CROP  P20 P20_c01.jpg scan_box=326,1448,539,1540 size=700x302
2026-12-02 08:27:53 UTC  CROP  P21 P21_c01.jpg scan_box=328,1550,585,1650 size=700x272
2026-12-02 08:27:53 UTC  CROP  P22 P22_c01.jpg scan_box=599,1490,1002,1616 size=700x219
2026-12-02 08:27:54 UTC  CROP  P23 P23_c01.jpg scan_box=1214,1470,1603,1576 size=700x191
2026-12-02 08:27:54 UTC  CROP  P30 P30_c01.jpg scan_box=333,1824,445,1902 size=700x488
2026-12-02 08:27:54 UTC  CROP  P31 P31_c01.jpg scan_box=757,1770,920,1863 size=700x399
2026-12-02 08:27:54 UTC  CROP  P34 P34_c01.jpg scan_box=785,1959,989,2030 size=700x244
2026-12-02 08:27:54 UTC  CROP  P35 P35_c01.jpg scan_box=784,2096,872,2152 size=700x445
2026-12-02 08:27:54 UTC  CROP  P36 P36_c01.jpg scan_box=1580,2053,1673,2153 size=651x700
2026-12-02 08:27:54 UTC  CROP  P37 P37_c01.jpg scan_box=15,606,295,1089 size=406x700
2026-12-02 08:28:44 UTC  CROP  P07 P07_c01.jpg scan_box=655,586,817,671 size=700x367
2026-12-02 08:28:44 UTC  CROP  P37 P37_c02.jpg scan_box=65,744,318,1051 size=577x700
2026-12-02 08:30:06 UTC  READINGS  places=25 letters=50 seen_sha256=5bbb4f8b2a7e1fdd73f9712914bb3b857a77b31e039f0e21d14793b186cf1cfa
2026-12-02 08:33:19 UTC  APPLY  places=25 changed=8 page_sha256=41e5208c74120fb96519c4d378c1f4045c394067c949509cabbb354b6897d556 answers_sha256=78aba9bc8e857831d8895d9153f7dbbfb15cb9ebfe6307e322dba0bdda135f08 unknown_commands=0
2026-12-02 08:33:19 UTC  DONE  all conditions hold
2026-12-02 09:05:33 UTC  DONE  all conditions hold
```
