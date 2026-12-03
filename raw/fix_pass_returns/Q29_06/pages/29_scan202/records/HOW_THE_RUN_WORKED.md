# How the run worked: Q29_06_29_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_06_29_202

Page: cote 29, scan 202. Written by tools/done.py from out/progress.log, 2026-12-03 09:01:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:56:51 UTC  PLACES  places=26 pictures=5 his=7 placed_by_map=46
2026-12-03 08:57:35 UTC  CROP  P01 P01_c01.jpg scan_box=437,67,555,146 size=700x469
2026-12-03 08:57:36 UTC  CROP  P04 P04_c01.jpg scan_box=1143,141,1227,211 size=700x583
2026-12-03 08:57:36 UTC  CROP  P06 P06_c01.jpg scan_box=1451,245,1536,321 size=700x626
2026-12-03 08:57:36 UTC  CROP  P09 P09_c01.jpg scan_box=624,397,803,453 size=700x219
2026-12-03 08:57:36 UTC  CROP  P14 P14_c01.jpg scan_box=521,434,1083,499 size=700x81
2026-12-03 08:57:36 UTC  CROP  P16 P16_c01.jpg scan_box=460,433,790,533 size=700x212
2026-12-03 08:57:36 UTC  CROP  P17 P17_c01.jpg scan_box=1086,456,1430,540 size=700x171
2026-12-03 08:57:36 UTC  CROP  P19 P19_c01.jpg scan_box=1111,532,1245,617 size=700x444
2026-12-03 08:57:37 UTC  CROP  P20 P20_c01.jpg scan_box=1283,540,1526,601 size=700x176
2026-12-03 08:57:37 UTC  CROP  P23 P23_c01.jpg scan_box=433,710,595,778 size=700x294
2026-12-03 08:57:37 UTC  CROP  P26 P26_c01.jpg scan_box=385,805,730,878 size=700x148
2026-12-03 08:57:37 UTC  CROP  P27 P27_c01.jpg scan_box=779,786,957,855 size=700x271
2026-12-03 08:57:37 UTC  CROP  P28 P28_c01.jpg scan_box=1359,887,1639,951 size=700x160
2026-12-03 08:57:37 UTC  CROP  P29 P29_c01.jpg scan_box=593,1265,1012,1344 size=700x132
2026-12-03 08:57:37 UTC  CROP  P30 P30_c01.jpg scan_box=1073,1261,1156,1321 size=700x506
2026-12-03 08:57:38 UTC  CROP  P31 P31_c01.jpg scan_box=1279,1230,1408,1332 size=700x553
2026-12-03 08:57:38 UTC  CROP  P32 P32_c01.jpg scan_box=465,1335,688,1425 size=700x283
2026-12-03 08:57:38 UTC  CROP  P33 P33_c01.jpg scan_box=777,1360,1033,1439 size=700x216
2026-12-03 08:57:38 UTC  CROP  P34 P34_c01.jpg scan_box=393,1464,707,1548 size=700x187
2026-12-03 08:57:38 UTC  CROP  P39 P39_c01.jpg scan_box=1147,1712,1248,1790 size=700x541
2026-12-03 08:57:38 UTC  CROP  P41 P41_c01.jpg scan_box=596,1777,679,1819 size=700x354
2026-12-03 08:57:38 UTC  CROP  P43 P43_c01.jpg scan_box=891,1752,1472,1823 size=700x86
2026-12-03 08:57:39 UTC  CROP  P45 P45_c01.jpg scan_box=681,1952,1133,2030 size=700x121
2026-12-03 08:58:46 UTC  CROP  P16 P16_c02.jpg scan_box=83,479,328,705 size=700x646 on=page.jpg
2026-12-03 08:58:46 UTC  CROP  P43 P43_c02.jpg scan_box=1101,1756,1236,1823 size=700x347
2026-12-03 08:58:46 UTC  CROP  P45 P45_c02.jpg scan_box=851,1979,979,2018 size=700x213
2026-12-03 08:58:46 UTC  CROP  P14 P14_c02.jpg scan_box=574,434,664,492 size=700x451
2026-12-03 08:58:46 UTC  CROP  P09 P09_c02.jpg scan_box=662,413,754,451 size=700x289
2026-12-03 08:59:41 UTC  READINGS  places=26 letters=52 seen_sha256=524ec872930a90a3bcda340c7dce1716b770b54770874a3d84ae1e6c19e35880
2026-12-03 09:01:14 UTC  APPLY  places=26 changed=3 page_sha256=83d2bfd960d03983891c7ee545abd50b4d69c237842e39a98b47c41e28ddfbf2 answers_sha256=f87db9dc3b4f47c7abfe3c0c64f69737c41d33a02b8c4ab8d987d975b1f55cc0 unknown_commands=0
2026-12-03 09:01:15 UTC  DONE  all conditions hold
```
