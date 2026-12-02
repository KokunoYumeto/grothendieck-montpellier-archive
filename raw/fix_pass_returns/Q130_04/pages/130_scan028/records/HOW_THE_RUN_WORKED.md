# How the run worked: Q130_04_130_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_04_130_028

Page: cote 130, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:59 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=19
2026-12-02 12:34:53 UTC  CROP  P01 P01_c01.jpg scan_box=338,68,453,171 size=700x627 on=page.jpg
2026-12-02 12:34:53 UTC  CROP  P02 P02_c01.jpg scan_box=1441,64,1638,170 size=700x377
2026-12-02 12:34:53 UTC  CROP  P03 P03_c01.jpg scan_box=824,195,985,288 size=700x404
2026-12-02 12:34:53 UTC  CROP  P04 P04_c01.jpg scan_box=1204,180,1432,283 size=700x316
2026-12-02 12:34:54 UTC  CROP  P05 P05_c01.jpg scan_box=1516,172,1703,293 size=700x453
2026-12-02 12:34:54 UTC  CROP  P06 P06_c01.jpg scan_box=1736,200,1949,279 size=700x260
2026-12-02 12:34:54 UTC  CROP  P07 P07_c01.jpg scan_box=1699,149,2101,215 size=700x115
2026-12-02 12:34:54 UTC  CROP  P07 P07_c02.jpg scan_box=533,247,1235,332 size=700x85
2026-12-02 12:34:54 UTC  CROP  P08 P08_c01.jpg scan_box=470,327,1347,380 size=700x42
2026-12-02 12:34:54 UTC  CROP  P11 P11_c01.jpg scan_box=965,434,1866,514 size=700x62
2026-12-02 12:34:55 UTC  CROP  P11 P11_c02.jpg scan_box=1438,514,1824,631 size=700x212
2026-12-02 12:34:55 UTC  CROP  P12 P12_c01.jpg scan_box=909,652,1568,766 size=700x121
2026-12-02 12:34:55 UTC  CROP  P13 P13_c01.jpg scan_box=1157,779,1743,860 size=700x97
2026-12-02 12:34:55 UTC  CROP  P14 P14_c01.jpg scan_box=248,852,749,974 size=700x170
2026-12-02 12:34:55 UTC  CROP  P15 P15_c01.jpg scan_box=694,1044,1072,1150 size=700x196 on=G03
2026-12-02 12:34:56 UTC  CROP  P17 P17_c01.jpg scan_box=1850,962,2132,1119 size=700x390 on=page.jpg
2026-12-02 12:34:56 UTC  CROP  P18 P18_c01.jpg scan_box=1557,1101,1713,1181 size=700x359
2026-12-02 12:34:56 UTC  CROP  P21 P21_c01.jpg scan_box=1340,1418,1629,1507 size=700x216
2026-12-02 12:36:42 UTC  READINGS  places=18 letters=35 seen_sha256=ac633cc38edd809282ab9e9c8a9850aaceed93f3c2384b522938a39201052ab7
2026-12-02 12:37:47 UTC  CROP  P07 P07_c03.jpg scan_box=530,288,1192,346 size=700x61
2026-12-02 12:37:47 UTC  CROP  P14 P14_c02.jpg scan_box=624,841,833,974 size=700x445
2026-12-02 12:37:47 UTC  CROP  P21 P21_c02.jpg scan_box=953,1410,1337,1512 size=700x186
2026-12-02 12:40:00 UTC  APPLY  places=18 changed=10 page_sha256=743c2cc463378a231d5c443aa926d0279298e9b40fc71f48fa182a29c9a75dd8 answers_sha256=b13fbf09e46b7b1c302fef8a40bb34d2c8f999fb0d6bc5fff7c955b271ef128f unknown_commands=0
2026-12-02 12:40:00 UTC  DONE  all conditions hold
2026-12-02 12:55:55 UTC  DONE  all conditions hold
```
