# How the run worked: Q60_01_60_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_01_60_015

Page: cote 60, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:28 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=17
2026-12-02 12:58:44 UTC  CROP  P04 P04_c01.jpg scan_box=183,824,562,957 size=700x246
2026-12-02 12:58:44 UTC  CROP  P05 P05_c01.jpg scan_box=287,1000,450,1135 size=700x580
2026-12-02 12:58:45 UTC  CROP  P05 P05_c02.jpg scan_box=513,988,799,1092 size=700x255
2026-12-02 12:58:45 UTC  CROP  P06 P06_c01.jpg scan_box=1091,1141,1401,1226 size=700x192
2026-12-02 12:58:45 UTC  CROP  P06 P06_c02.jpg scan_box=992,1241,1295,1341 size=700x231
2026-12-02 12:58:45 UTC  CROP  P07 P07_c01.jpg scan_box=204,1414,639,1588 size=700x280
2026-12-02 12:58:46 UTC  CROP  P09 P09_c01.jpg scan_box=502,1553,750,1656 size=700x291
2026-12-02 12:58:46 UTC  CROP  P10 P10_c01.jpg scan_box=768,1513,1056,1584 size=700x173
2026-12-02 12:58:47 UTC  CROP  P10 P10_c02.jpg scan_box=1039,1499,1330,1572 size=700x176
2026-12-02 12:58:49 UTC  CROP  P12 P12_c01.jpg scan_box=969,1608,1108,1702 size=700x473 on=G03
2026-12-02 12:58:49 UTC  CROP  P14 P14_c01.jpg scan_box=577,1846,796,1920 size=700x237
2026-12-02 12:58:49 UTC  CROP  P15 P15_c01.jpg scan_box=1220,1801,1526,1886 size=700x194
2026-12-02 12:58:50 UTC  CROP  P17 P17_c01.jpg scan_box=371,1966,685,2055 size=700x198
2026-12-02 12:58:50 UTC  CROP  P17 P17_c02.jpg scan_box=726,1963,1045,2054 size=700x200
2026-12-02 12:59:55 UTC  READINGS  places=10 letters=18 seen_sha256=d1ceea6f8325a85697969fddb5977f51ab7d883cf7f89a280a6609f5e5cf1376
2026-12-02 13:02:07 UTC  CROP  P12 P12_c02.jpg scan_box=1052,1625,1554,1716 size=700x127 on=G04
2026-12-02 13:02:07 UTC  CROP  P14 P14_c02.jpg scan_box=356,1848,578,1924 size=700x240
2026-12-02 13:02:07 UTC  CROP  P17 P17_c03.jpg scan_box=695,1980,874,2043 size=700x246
2026-12-02 13:02:07 UTC  CROP  P12 P12_c03.jpg scan_box=217,1670,366,1757 size=700x409 on=G04
2026-12-02 13:05:53 UTC  APPLY  places=10 changed=6 page_sha256=700a70293ebb810a09ea76fd96a81db34173610ceebae0af41f46e49fd94973b answers_sha256=ed94448e9c23f8e4772314edbdd6e9afa97a3cd1d4a4db6c9570a45c076837de unknown_commands=0
2026-12-02 13:05:53 UTC  DONE  all conditions hold
2026-12-02 13:08:26 UTC  DONE  all conditions hold
```
