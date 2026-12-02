# How the run worked: Q84_11_84_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_11_84_192

Page: cote 84, scan 192. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:47 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=26
2026-12-02 11:55:34 UTC  CROP  P01 P01_c01.jpg scan_box=328,55,668,137 size=700x169
2026-12-02 11:55:34 UTC  CROP  P01 P01_c02.jpg scan_box=339,139,678,207 size=700x140
2026-12-02 11:55:34 UTC  CROP  P03 P03_c01.jpg scan_box=337,299,803,366 size=700x101
2026-12-02 11:55:34 UTC  CROP  P04 P04_c01.jpg scan_box=952,292,1080,347 size=700x301
2026-12-02 11:55:35 UTC  CROP  P05 P05_c01.jpg scan_box=369,337,813,401 size=700x101
2026-12-02 11:55:35 UTC  CROP  P06 P06_c01.jpg scan_box=705,386,949,451 size=700x186
2026-12-02 11:55:35 UTC  CROP  P08 P08_c01.jpg scan_box=191,590,509,719 size=700x284
2026-12-02 11:55:35 UTC  CROP  P08 P08_c02.jpg scan_box=558,572,866,700 size=700x291
2026-12-02 11:55:36 UTC  CROP  P09 P09_c01.jpg scan_box=1007,556,1618,657 size=700x116
2026-12-02 11:55:36 UTC  CROP  P10 P10_c01.jpg scan_box=1039,797,1430,884 size=700x156
2026-12-02 11:55:36 UTC  CROP  P10 P10_c02.jpg scan_box=1477,747,1680,838 size=700x314
2026-12-02 11:55:36 UTC  CROP  P11 P11_c01.jpg scan_box=429,743,761,868 size=700x264
2026-12-02 11:55:37 UTC  CROP  P12 P12_c01.jpg scan_box=356,866,737,989 size=700x226
2026-12-02 11:55:37 UTC  CROP  P13 P13_c01.jpg scan_box=1045,890,1515,1031 size=700x210
2026-12-02 11:55:37 UTC  CROP  P14 P14_c01.jpg scan_box=828,1068,913,1137 size=700x568
2026-12-02 11:55:37 UTC  CROP  P15 P15_c01.jpg scan_box=1311,1057,1553,1214 size=700x454
2026-12-02 11:55:37 UTC  CROP  P16 P16_c01.jpg scan_box=229,1376,496,1488 size=700x294
2026-12-02 11:55:37 UTC  CROP  P17 P17_c01.jpg scan_box=596,1316,744,1471 size=668x700
2026-12-02 11:55:38 UTC  CROP  P18 P18_c01.jpg scan_box=822,1280,1127,1379 size=700x227
2026-12-02 11:55:38 UTC  CROP  P19 P19_c01.jpg scan_box=949,1361,1259,1457 size=700x217
2026-12-02 11:55:38 UTC  CROP  P21 P21_c01.jpg scan_box=1144,1328,1540,1413 size=700x150
2026-12-02 11:55:38 UTC  CROP  P22 P22_c01.jpg scan_box=1051,1463,1287,1555 size=700x273
2026-12-02 11:55:38 UTC  CROP  P23 P23_c01.jpg scan_box=943,1582,1410,1685 size=700x154
2026-12-02 11:55:38 UTC  CROP  P23 P23_c02.jpg scan_box=1449,1557,1665,1663 size=700x344
2026-12-02 11:55:39 UTC  CROP  P24 P24_c01.jpg scan_box=1073,1705,1400,1930 size=700x482
2026-12-02 11:55:39 UTC  CROP  P24 P24_c02.jpg scan_box=1341,1943,1670,2082 size=700x296
2026-12-02 11:55:39 UTC  CROP  P25 P25_c01.jpg scan_box=919,2137,1224,2245 size=700x248
2026-12-02 11:55:39 UTC  CROP  P25 P25_c02.jpg scan_box=1228,2128,1536,2224 size=700x218
2026-12-02 11:58:29 UTC  READINGS  places=22 letters=39 seen_sha256=a8d61ea5fadb7737293a70b6ed9cf08d79d3ec3e34a6f8e2d1e74d715c736238
2026-12-02 11:59:12 UTC  CROP  P03 P03_c02.jpg scan_box=558,297,818,380 size=700x223
2026-12-02 11:59:12 UTC  CROP  P15 P15_c02.jpg scan_box=1437,1063,1549,1141 size=700x488
2026-12-02 11:59:13 UTC  CROP  P24 P24_c03.jpg scan_box=946,1697,1050,1768 size=700x478
2026-12-02 12:10:10 UTC  APPLY  places=22 changed=17 page_sha256=8d63552a3248929e1ea734e9a7ab241f15d08c4cd89449fc24c3efe673626464 answers_sha256=8a8232cd7f408e82b41dbdb776e36007d4f4c53091877677cfc03a9846b1ac16 unknown_commands=0
2026-12-02 12:10:10 UTC  DONE  all conditions hold
2026-12-02 12:10:44 UTC  DONE  all conditions hold
```
