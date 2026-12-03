# How the run worked: Q29_25_29_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_25_29_167

Page: cote 29, scan 167. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:27:37 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=29
2026-12-03 12:28:25 UTC  CROP  P01 P01_c01.jpg scan_box=741,15,875,99 size=700x439
2026-12-03 12:28:25 UTC  CROP  P01 P01_c02.jpg scan_box=1191,13,1643,110 size=700x150
2026-12-03 12:28:25 UTC  CROP  P02 P02_c01.jpg scan_box=367,120,455,183 size=700x501
2026-12-03 12:28:25 UTC  CROP  P04 P04_c01.jpg scan_box=1022,114,1222,211 size=700x340
2026-12-03 12:28:25 UTC  CROP  P05 P05_c01.jpg scan_box=820,226,1126,329 size=700x236
2026-12-03 12:28:25 UTC  CROP  P06 P06_c01.jpg scan_box=1166,212,1443,292 size=700x202
2026-12-03 12:28:26 UTC  CROP  P07 P07_c01.jpg scan_box=379,400,851,527 size=700x188
2026-12-03 12:28:26 UTC  CROP  P08 P08_c01.jpg scan_box=853,384,1160,499 size=700x262
2026-12-03 12:28:26 UTC  CROP  P09 P09_c01.jpg scan_box=1349,390,1459,462 size=700x458
2026-12-03 12:28:26 UTC  CROP  P10 P10_c01.jpg scan_box=1456,385,1657,475 size=700x313
2026-12-03 12:28:26 UTC  CROP  P11 P11_c01.jpg scan_box=961,503,1137,595 size=700x366
2026-12-03 12:28:26 UTC  CROP  P12 P12_c01.jpg scan_box=1202,497,1443,596 size=700x288
2026-12-03 12:28:26 UTC  CROP  P14 P14_c01.jpg scan_box=1122,577,1635,690 size=700x154
2026-12-03 12:28:27 UTC  CROP  P15 P15_c01.jpg scan_box=1370,797,1459,855 size=700x456 on=G03
2026-12-03 12:28:27 UTC  CROP  P16 P16_c01.jpg scan_box=1482,790,1591,842 size=700x334
2026-12-03 12:28:27 UTC  CROP  P17 P17_c01.jpg scan_box=357,900,657,1022 size=700x285 on=page.jpg
2026-12-03 12:28:27 UTC  CROP  P18 P18_c01.jpg scan_box=858,893,1209,1018 size=700x249 on=page.jpg
2026-12-03 12:28:27 UTC  CROP  P19 P19_c01.jpg scan_box=334,991,673,1140 size=700x308 on=page.jpg
2026-12-03 12:28:28 UTC  CROP  P21 P21_c01.jpg scan_box=1518,1290,1654,1359 size=700x355
2026-12-03 12:28:28 UTC  CROP  P23 P23_c01.jpg scan_box=973,1411,1270,1493 size=700x193
2026-12-03 12:28:28 UTC  CROP  P25 P25_c01.jpg scan_box=338,1563,812,1666 size=700x152
2026-12-03 12:28:28 UTC  CROP  P26 P26_c01.jpg scan_box=823,1592,1048,1656 size=700x199
2026-12-03 12:28:28 UTC  CROP  P27 P27_c01.jpg scan_box=1483,1525,1585,1601 size=700x522
2026-12-03 12:28:28 UTC  CROP  P28 P28_c01.jpg scan_box=370,1623,834,1721 size=700x148
2026-12-03 12:28:29 UTC  CROP  P29 P29_c01.jpg scan_box=354,1713,984,1824 size=700x123
2026-12-03 12:28:29 UTC  CROP  P29 P29_c02.jpg scan_box=338,1805,1068,2078 size=700x262
2026-12-03 12:28:29 UTC  CROP  P30 P30_c01.jpg scan_box=63,192,266,378 size=700x641 on=G01
2026-12-03 12:28:29 UTC  CROP  P32 P32_c01.jpg scan_box=62,193,273,385 size=700x637 on=G01
2026-12-03 12:29:15 UTC  READINGS  places=27 letters=52 seen_sha256=b93275c0d566dbc39850642352c12cd69c1453fbd7343e19841c0ff73489b28a
2026-12-03 12:29:33 UTC  CROP  P32 P32_c02.jpg scan_box=246,597,611,732 size=700x259 on=G03
2026-12-03 12:29:33 UTC  CROP  X01 X01_c01.jpg scan_box=1421,281,1550,409 size=700x695 on=G01
2026-12-03 12:32:58 UTC  APPLY  places=27 changed=13 page_sha256=0555afbbd2b44acbca4c3eb8c239f8ecc4f1204c02e4ba5cb1ac7f054a1fd5db answers_sha256=1037735f50414463eb3b643212a45bc080043e3ca012ddafd3b5ed8cc141fed0 unknown_commands=0
2026-12-03 12:32:58 UTC  DONE  all conditions hold
```
