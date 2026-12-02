# How the run worked: Q62_06_62_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_06_62_081

Page: cote 62, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 12:03:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: P04 (none (G01 x0.97)).

## The log

```
2026-12-02 11:36:04 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=21
2026-12-02 11:37:33 UTC  CROP  P01 P01_c01.jpg scan_box=316,113,378,160 size=700x531
2026-12-02 11:37:33 UTC  CROP  P02 P02_c01.jpg scan_box=421,113,525,163 size=700x337
2026-12-02 11:37:34 UTC  CROP  P05 P05_c01.jpg scan_box=920,229,1173,289 size=700x166
2026-12-02 11:37:34 UTC  CROP  P06 P06_c01.jpg scan_box=544,371,836,453 size=700x197
2026-12-02 11:37:34 UTC  CROP  P06 P06_c02.jpg scan_box=960,387,1210,461 size=700x207
2026-12-02 11:37:34 UTC  CROP  P07 P07_c01.jpg scan_box=799,481,1027,585 size=700x319
2026-12-02 11:37:34 UTC  CROP  P07 P07_c02.jpg scan_box=1083,494,1400,590 size=700x212
2026-12-02 11:37:34 UTC  CROP  P08 P08_c01.jpg scan_box=412,652,559,758 size=700x505
2026-12-02 11:37:35 UTC  CROP  P09 P09_c01.jpg scan_box=250,825,352,907 size=700x563
2026-12-02 11:37:35 UTC  CROP  P10 P10_c01.jpg scan_box=593,803,948,953 size=700x296
2026-12-02 11:37:35 UTC  CROP  P10 P10_c02.jpg scan_box=1170,804,1496,943 size=700x298
2026-12-02 11:37:35 UTC  CROP  P11 P11_c01.jpg scan_box=537,979,730,1071 size=700x334
2026-12-02 11:37:35 UTC  CROP  P11 P11_c02.jpg scan_box=929,986,1174,1095 size=700x311
2026-12-02 11:37:35 UTC  CROP  P12 P12_c01.jpg scan_box=960,1230,1357,1311 size=700x143
2026-12-02 11:37:36 UTC  CROP  P13 P13_c01.jpg scan_box=767,1374,952,1548 size=700x658
2026-12-02 11:37:36 UTC  CROP  P13 P13_c02.jpg scan_box=984,1370,1387,1522 size=700x264
2026-12-02 11:37:36 UTC  CROP  P14 P14_c01.jpg scan_box=442,1474,879,1560 size=700x138
2026-12-02 11:37:36 UTC  CROP  P15 P15_c01.jpg scan_box=875,1476,1222,1546 size=700x141
2026-12-02 11:37:36 UTC  CROP  P16 P16_c01.jpg scan_box=303,1531,400,1629 size=693x700
2026-12-02 11:37:36 UTC  CROP  P18 P18_c01.jpg scan_box=345,1813,718,1931 size=700x221
2026-12-02 11:37:37 UTC  CROP  P21 P21_c01.jpg scan_box=904,2055,1287,2149 size=700x172
2026-12-02 11:38:11 UTC  CROP  P15 P15_c02.jpg scan_box=879,1513,1249,1575 size=700x117
2026-12-02 11:38:51 UTC  READINGS  places=17 letters=33 seen_sha256=2d32012bee3dbb505374ea5c8f9bdafbcd39f8e6740f7fe4a0c73057ef061f66
2026-12-02 11:40:10 UTC  CROP  P15 P15_c03.jpg scan_box=1031,1513,1263,1570 size=700x172
2026-12-02 11:40:11 UTC  CROP  X01 X01_c01.jpg scan_box=536,637,1027,788 size=700x215 on=G02
2026-12-02 11:40:11 UTC  CROP  X02 X02_c01.jpg scan_box=1191,1498,1450,1571 size=700x197 on=G04
2026-12-02 11:41:51 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 11:42:02 UTC  APPLY  places=17 changed=9 page_sha256=8e24b74b461bb5907abdcc9ffe29de4003d10d773059536862ce29a392010b25 answers_sha256=e73ef60f151bdf224a826212ca978b48326f9ca80d90cb3c1e67629d2fdadb7d unknown_commands=0
2026-12-02 11:42:02 UTC  DONE  all conditions hold
2026-12-02 12:03:51 UTC  DONE  all conditions hold
```
