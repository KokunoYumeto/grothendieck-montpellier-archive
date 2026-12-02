# How the run worked: Q122_02_122_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_02_122_020

Page: cote 122, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:49 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=13
2026-12-02 12:39:09 UTC  CROP  P01 P01_c01.jpg scan_box=560,37,811,128 size=700x254
2026-12-02 12:39:09 UTC  CROP  P01 P01_c02.jpg scan_box=625,201,881,286 size=700x232
2026-12-02 12:39:09 UTC  CROP  P01 P01_c03.jpg scan_box=291,267,530,382 size=700x337
2026-12-02 12:39:10 UTC  CROP  P01 P01_c04.jpg scan_box=493,119,600,205 size=700x563
2026-12-02 12:39:10 UTC  CROP  P04 P04_c01.jpg scan_box=769,353,999,506 size=700x466
2026-12-02 12:39:10 UTC  CROP  P05 P05_c01.jpg scan_box=944,489,1094,581 size=700x429
2026-12-02 12:39:11 UTC  CROP  P05 P05_c02.jpg scan_box=1487,490,1673,571 size=700x305
2026-12-02 12:39:11 UTC  CROP  P05 P05_c03.jpg scan_box=298,663,529,886 size=700x676
2026-12-02 12:39:11 UTC  CROP  P06 P06_c01.jpg scan_box=1112,1015,1383,1101 size=700x222
2026-12-02 12:39:11 UTC  CROP  P06 P06_c02.jpg scan_box=964,879,1130,1002 size=700x519
2026-12-02 12:39:12 UTC  CROP  P08 P08_c01.jpg scan_box=944,1326,1039,1387 size=700x449
2026-12-02 12:39:12 UTC  CROP  P09 P09_c01.jpg scan_box=424,1571,627,1756 size=700x638
2026-12-02 12:39:13 UTC  CROP  P09 P09_c02.jpg scan_box=710,1576,846,1664 size=700x453
2026-12-02 12:39:13 UTC  CROP  P09 P09_c03.jpg scan_box=605,1407,752,1488 size=700x386
2026-12-02 12:39:13 UTC  CROP  P10 P10_c01.jpg scan_box=542,1905,788,1996 size=700x259
2026-12-02 12:39:14 UTC  CROP  P10 P10_c02.jpg scan_box=795,1919,1085,2030 size=700x268
2026-12-02 12:39:14 UTC  CROP  P11 P11_c01.jpg scan_box=575,2069,934,2156 size=700x170
2026-12-02 12:39:15 UTC  CROP  P14 P14_c01.jpg scan_box=1086,17,1364,91 size=700x186 on=G01
2026-12-02 12:39:15 UTC  CROP  P15 P15_c01.jpg scan_box=1003,154,1678,238 size=700x87 on=G01
2026-12-02 12:39:15 UTC  CROP  P16 P16_c01.jpg scan_box=1261,668,1655,840 size=700x306 on=G03
2026-12-02 12:39:16 UTC  CROP  P17 P17_c01.jpg scan_box=1000,1101,1390,1269 size=700x302 on=G04
2026-12-02 12:39:16 UTC  CROP  P17 P17_c02.jpg scan_box=1060,1207,1711,1315 size=700x116 on=G05
2026-12-02 12:39:16 UTC  CROP  P18 P18_c01.jpg scan_box=1131,2122,1696,2227 size=700x130 on=G07
2026-12-02 12:41:04 UTC  READINGS  places=16 letters=32 seen_sha256=bd0e74d04e0da57344c18be7b53836901c5eea3af0d677f0f3b933215ef0cbcf
2026-12-02 12:43:12 UTC  CROP  P16 P16_c02.jpg scan_box=1182,1212,1435,1264 size=700x144 on=G05
2026-12-02 12:43:13 UTC  CROP  P17 P17_c03.jpg scan_box=338,1843,524,1939 size=700x361 on=G07
2026-12-02 12:45:29 UTC  APPLY  places=16 changed=8 page_sha256=f8885c1e8793270b3c37e9393720c19c77673a54fe89e145f10935cdfe6f6d65 answers_sha256=bf31ae2ee29a7b1c99b2dc3e41e69e1188fddeffe101b9e22fe67ddf32c05238 unknown_commands=0
2026-12-02 12:45:29 UTC  DONE  all conditions hold
2026-12-02 13:02:05 UTC  DONE  all conditions hold
```
