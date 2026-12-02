# How the run worked: Q98_03_98_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_03_98_027

Page: cote 98, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SKELETON | 10 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 11 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:34 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=32
2026-12-02 12:22:39 UTC  CROP  P01 P01_c01.jpg scan_box=694,77,972,146 size=700x174
2026-12-02 12:22:39 UTC  CROP  P02 P02_c01.jpg scan_box=301,171,581,243 size=700x180
2026-12-02 12:22:40 UTC  CROP  P04 P04_c01.jpg scan_box=1356,177,1540,264 size=700x331
2026-12-02 12:22:40 UTC  CROP  P05 P05_c01.jpg scan_box=317,281,405,336 size=700x438
2026-12-02 12:22:40 UTC  CROP  P06 P06_c01.jpg scan_box=586,271,800,340 size=700x226
2026-12-02 12:22:40 UTC  CROP  P07 P07_c01.jpg scan_box=323,376,410,422 size=700x370
2026-12-02 12:22:41 UTC  CROP  P08 P08_c01.jpg scan_box=1070,364,1388,434 size=700x154
2026-12-02 12:22:41 UTC  CROP  P10 P10_c01.jpg scan_box=446,634,605,717 size=700x365
2026-12-02 12:22:41 UTC  CROP  P12 P12_c01.jpg scan_box=1312,728,1532,801 size=700x232
2026-12-02 12:22:41 UTC  CROP  P13 P13_c01.jpg scan_box=1003,810,1168,893 size=700x352
2026-12-02 12:22:42 UTC  CROP  P14 P14_c01.jpg scan_box=1243,923,1482,991 size=700x199
2026-12-02 12:22:42 UTC  CROP  P15 P15_c01.jpg scan_box=1475,911,1616,984 size=700x362
2026-12-02 12:22:42 UTC  CROP  P16 P16_c01.jpg scan_box=414,982,877,1079 size=700x147
2026-12-02 12:22:42 UTC  CROP  P17 P17_c01.jpg scan_box=718,1057,1087,1151 size=700x178
2026-12-02 12:22:42 UTC  CROP  P18 P18_c01.jpg scan_box=1245,1070,1512,1138 size=700x178
2026-12-02 12:22:43 UTC  CROP  P19 P19_c01.jpg scan_box=683,1208,1096,1285 size=700x131
2026-12-02 12:22:43 UTC  CROP  P20 P20_c01.jpg scan_box=776,1301,1137,1373 size=700x140
2026-12-02 12:22:43 UTC  CROP  P22 P22_c01.jpg scan_box=583,1398,750,1464 size=700x277
2026-12-02 12:22:43 UTC  CROP  P23 P23_c01.jpg scan_box=1344,1354,1506,1460 size=700x458
2026-12-02 12:22:44 UTC  CROP  P24 P24_c01.jpg scan_box=460,1463,913,1554 size=700x141
2026-12-02 12:22:44 UTC  CROP  P26 P26_c01.jpg scan_box=856,1565,1204,1644 size=700x159
2026-12-02 12:22:44 UTC  CROP  P27 P27_c01.jpg scan_box=466,1668,675,1743 size=700x251
2026-12-02 12:22:44 UTC  CROP  P28 P28_c01.jpg scan_box=978,1659,1246,1740 size=700x212
2026-12-02 12:22:44 UTC  CROP  P30 P30_c01.jpg scan_box=1281,1748,1395,1817 size=700x424
2026-12-02 12:22:45 UTC  CROP  P31 P31_c01.jpg scan_box=1188,1865,1351,1951 size=700x369
2026-12-02 12:22:45 UTC  CROP  P33 P33_c01.jpg scan_box=125,1212,229,1315 size=700x693 on=page.jpg
2026-12-02 12:22:45 UTC  CROP  P34 P34_c01.jpg scan_box=157,1654,239,1753 size=580x700 on=G05
2026-12-02 12:22:45 UTC  CROP  P35 P35_c01.jpg scan_box=156,1921,297,2066 size=681x700 on=page.jpg
2026-12-02 12:25:09 UTC  CROP  X01 X01_c01.jpg scan_box=1405,1475,1537,1572 size=700x514 on=G05
2026-12-02 12:25:09 UTC  CROP  X02 X02_c01.jpg scan_box=1015,1741,1178,1827 size=700x369 on=G05
2026-12-02 12:27:19 UTC  READINGS  places=29 letters=57 seen_sha256=9b96a386d26b88e3dd26e8999d781e591e1b5fe74744f12855a42436a8d39cbd
2026-12-02 12:37:38 UTC  CROP  X01 X01_c02.jpg scan_box=295,168,438,243 size=700x367 on=G01
2026-12-02 12:42:46 UTC  APPLY  places=29 changed=16 page_sha256=f67d8efa68b7386968edb28122005a6d5a2a8d2aa6e6646a6338eb639b2e9e89 answers_sha256=4c1d0c9caf8cb036f87d8ceb758697faa9d572409d6852d3db5d83a2c46c56b4 unknown_commands=0
2026-12-02 12:42:46 UTC  DONE  all conditions hold
2026-12-02 12:44:12 UTC  DONE  all conditions hold
```
