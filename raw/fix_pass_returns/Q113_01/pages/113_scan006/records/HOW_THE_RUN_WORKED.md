# How the run worked: Q113_01_113_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q113_01_113_006

Page: cote 113, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:44 UTC.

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
| a letter | 4 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:41:25 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=18
2026-12-02 19:42:05 UTC  CROP  P01 P01_c01.jpg scan_box=218,108,721,413 size=700x424
2026-12-02 19:42:05 UTC  CROP  P01 P01_c02.jpg scan_box=874,123,1394,393 size=700x363
2026-12-02 19:42:06 UTC  CROP  P01 P01_c03.jpg scan_box=1569,158,2131,385 size=700x283
2026-12-02 19:42:06 UTC  CROP  P02 P02_c01.jpg scan_box=479,433,724,567 size=700x383
2026-12-02 19:42:07 UTC  CROP  P03 P03_c01.jpg scan_box=456,583,669,696 size=700x371
2026-12-02 19:42:07 UTC  CROP  P03 P03_c02.jpg scan_box=1160,575,1453,677 size=700x244
2026-12-02 19:42:08 UTC  CROP  P04 P04_c01.jpg scan_box=1282,672,1677,811 size=700x246
2026-12-02 19:42:08 UTC  CROP  P05 P05_c01.jpg scan_box=620,889,778,970 size=700x359 on=G02
2026-12-02 19:42:09 UTC  CROP  P06 P06_c01.jpg scan_box=901,856,1377,1031 size=700x257
2026-12-02 19:42:10 UTC  CROP  P06 P06_c02.jpg scan_box=1392,845,1809,1036 size=700x321
2026-12-02 19:42:10 UTC  CROP  P07 P07_c01.jpg scan_box=938,1025,1344,1231 size=700x355
2026-12-02 19:42:11 UTC  CROP  P07 P07_c02.jpg scan_box=1413,995,1688,1156 size=700x410
2026-12-02 19:42:11 UTC  CROP  P08 P08_c01.jpg scan_box=232,1245,471,1373 size=700x375 on=G04
2026-12-02 19:42:11 UTC  CROP  P10 P10_c01.jpg scan_box=1620,1362,2041,1517 size=700x258
2026-12-02 19:42:12 UTC  CROP  P12 P12_c01.jpg scan_box=456,2004,847,2136 size=700x236
2026-12-02 19:42:12 UTC  CROP  P13 P13_c01.jpg scan_box=228,2158,604,2250 size=700x171
2026-12-02 19:42:13 UTC  CROP  P14 P14_c01.jpg scan_box=477,2235,875,2376 size=700x248
2026-12-02 19:42:13 UTC  CROP  P15 P15_c01.jpg scan_box=468,2383,866,2510 size=700x223
2026-12-02 19:42:14 UTC  CROP  P15 P15_c02.jpg scan_box=868,2349,1667,2451 size=700x89
2026-12-02 19:42:14 UTC  CROP  P17 P17_c01.jpg scan_box=435,2712,1012,2823 size=700x135
2026-12-02 19:42:14 UTC  CROP  P17 P17_c02.jpg scan_box=1111,2684,1589,2800 size=700x170
2026-12-02 19:42:15 UTC  CROP  P19 P19_c01.jpg scan_box=1571,429,1817,663 size=700x666 on=G02
2026-12-02 19:42:15 UTC  CROP  P20 P20_c01.jpg scan_box=1751,641,2182,880 size=700x388 on=G02
2026-12-02 19:42:57 UTC  READINGS  places=16 letters=30 seen_sha256=4b9831246c4ae373d351e370fbfbc7ccc62d773fd5f867c977e8a230490ae463
2026-12-02 19:43:32 UTC  CROP  P15 P15_c03.jpg scan_box=1522,2338,1645,2448 size=700x626
2026-12-02 19:43:33 UTC  CROP  P01 P01_c04.jpg scan_box=730,128,866,232 size=700x535
2026-12-02 19:44:44 UTC  APPLY  places=16 changed=11 page_sha256=1c5f968a3b514188df62a6e74d3b7c6c2819ea7e48cadc8873d92a61e1205b28 answers_sha256=7beeef202a1a00c83c6d46ea83d2d237fd15c92fb8b1267c9a68edb47e000825 unknown_commands=0
2026-12-02 19:44:44 UTC  DONE  all conditions hold
```
