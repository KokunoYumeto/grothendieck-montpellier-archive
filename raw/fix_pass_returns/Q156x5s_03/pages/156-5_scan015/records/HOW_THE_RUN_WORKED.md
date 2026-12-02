# How the run worked: Q156x5s_03_156-5_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_03_156-5_015

Page: cote 156-5, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 15:40:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:34:51 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=27
2026-12-02 15:35:59 UTC  CROP  P01 P01_c01.jpg scan_box=272,265,462,359 size=700x346
2026-12-02 15:35:59 UTC  CROP  P02 P02_c01.jpg scan_box=1437,353,1579,463 size=700x542
2026-12-02 15:35:59 UTC  CROP  P07 P07_c01.jpg scan_box=731,784,928,867 size=700x295
2026-12-02 15:35:59 UTC  CROP  P08 P08_c01.jpg scan_box=910,842,1338,965 size=700x201
2026-12-02 15:36:00 UTC  CROP  P09 P09_c01.jpg scan_box=765,1048,962,1136 size=700x313
2026-12-02 15:36:00 UTC  CROP  P10 P10_c01.jpg scan_box=1010,1035,1217,1183 size=700x500
2026-12-02 15:36:00 UTC  CROP  P11 P11_c01.jpg scan_box=1300,1038,1391,1133 size=671x700
2026-12-02 15:36:00 UTC  CROP  P12 P12_c01.jpg scan_box=981,1128,1352,1310 size=700x343
2026-12-02 15:36:00 UTC  CROP  P13 P13_c01.jpg scan_box=292,1289,712,1391 size=700x170
2026-12-02 15:36:01 UTC  CROP  P14 P14_c01.jpg scan_box=311,1410,564,1483 size=700x202
2026-12-02 15:36:01 UTC  CROP  P15 P15_c01.jpg scan_box=1035,1353,1337,1437 size=700x195
2026-12-02 15:36:01 UTC  CROP  P16 P16_c01.jpg scan_box=658,1421,867,1505 size=700x281
2026-12-02 15:36:01 UTC  CROP  P17 P17_c01.jpg scan_box=760,1449,914,1525 size=700x345
2026-12-02 15:36:01 UTC  CROP  P18 P18_c01.jpg scan_box=1101,1428,1260,1507 size=700x348
2026-12-02 15:36:01 UTC  CROP  P19 P19_c01.jpg scan_box=1356,1413,1517,1484 size=700x309
2026-12-02 15:36:01 UTC  CROP  P20 P20_c01.jpg scan_box=978,1505,1146,1582 size=700x321
2026-12-02 15:36:02 UTC  CROP  P21 P21_c01.jpg scan_box=302,1586,999,1717 size=700x132
2026-12-02 15:36:02 UTC  CROP  P22 P22_c01.jpg scan_box=1283,1717,1592,1823 size=700x240
2026-12-02 15:36:02 UTC  CROP  P23 P23_c01.jpg scan_box=645,1865,978,1947 size=700x172
2026-12-02 15:36:02 UTC  CROP  P24 P24_c01.jpg scan_box=300,1947,574,2044 size=700x248
2026-12-02 15:36:02 UTC  CROP  P25 P25_c01.jpg scan_box=296,2033,413,2126 size=700x556
2026-12-02 15:36:03 UTC  CROP  P26 P26_c01.jpg scan_box=858,1976,1314,2078 size=700x157
2026-12-02 15:36:03 UTC  CROP  P28 P28_c01.jpg scan_box=259,39,906,363 size=700x351
2026-12-02 15:37:29 UTC  READINGS  places=25 letters=40 seen_sha256=b1bbe6174b0b75c6f75717c5caa8c5eda4933f3bab7efd097c1a199a687bf53f
2026-12-02 15:38:24 UTC  CROP  P08 P08_c02.jpg scan_box=718,853,889,948 size=700x389
2026-12-02 15:38:24 UTC  CROP  P28 P28_c02.jpg scan_box=1612,817,1676,894 size=582x700
2026-12-02 15:38:24 UTC  CROP  P30 P30_c01.jpg scan_box=1620,1939,1676,2027 size=445x700
2026-12-02 15:38:25 UTC  CROP  X01 X01_c01.jpg scan_box=468,373,671,475 size=700x352 on=G01
2026-12-02 15:38:25 UTC  CROP  X02 X02_c01.jpg scan_box=1270,467,1474,544 size=700x264 on=G01
2026-12-02 15:38:25 UTC  CROP  X03 X03_c01.jpg scan_box=728,1853,964,1938 size=700x252 on=G04
2026-12-02 15:40:47 UTC  APPLY  places=25 changed=18 page_sha256=ed73503240eaddb5b371209d3de6444e42ccd5793328bdf59e9bc1b0a541eb45 answers_sha256=8c2f0906aa5c2cc56d5323f43a0997c796a763d98ca176211fb6135723924a5b unknown_commands=0
2026-12-02 15:40:47 UTC  DONE  all conditions hold
```
