# How the run worked: Q57_26_57_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_26_57_142

Page: cote 57, scan 142. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:55 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=19
2026-12-03 15:28:05 UTC  CROP  P01 P01_c01.jpg scan_box=525,166,798,313 size=700x377
2026-12-03 15:28:05 UTC  CROP  P02 P02_c01.jpg scan_box=596,223,778,317 size=700x362
2026-12-03 15:28:06 UTC  CROP  P03 P03_c01.jpg scan_box=966,235,1030,294 size=700x645
2026-12-03 15:28:06 UTC  CROP  P04 P04_c01.jpg scan_box=860,295,969,367 size=700x462
2026-12-03 15:28:06 UTC  CROP  P05 P05_c01.jpg scan_box=173,376,491,469 size=700x205
2026-12-03 15:28:06 UTC  CROP  P07 P07_c01.jpg scan_box=247,603,482,713 size=700x328
2026-12-03 15:28:07 UTC  CROP  P07 P07_c02.jpg scan_box=475,609,698,800 size=700x600
2026-12-03 15:28:07 UTC  CROP  P07 P07_c03.jpg scan_box=823,598,1129,700 size=700x233
2026-12-03 15:28:07 UTC  CROP  P08 P08_c01.jpg scan_box=1175,710,1318,791 size=700x397
2026-12-03 15:28:08 UTC  CROP  P08 P08_c02.jpg scan_box=1072,784,1237,908 size=700x526
2026-12-03 15:28:08 UTC  CROP  P09 P09_c01.jpg scan_box=57,815,282,983 size=700x523 on=page.jpg
2026-12-03 15:28:08 UTC  CROP  P10 P10_c01.jpg scan_box=477,953,776,1060 size=700x251
2026-12-03 15:28:09 UTC  CROP  P10 P10_c02.jpg scan_box=455,1046,905,1131 size=700x132
2026-12-03 15:28:09 UTC  CROP  P14 P14_c01.jpg scan_box=232,1616,894,1717 size=700x107
2026-12-03 15:28:09 UTC  CROP  P15 P15_c01.jpg scan_box=266,1769,353,1854 size=700x684
2026-12-03 15:28:10 UTC  CROP  P16 P16_c01.jpg scan_box=1249,1678,1623,1791 size=700x211
2026-12-03 15:28:10 UTC  CROP  P18 P18_c01.jpg scan_box=1108,1782,1498,1892 size=700x197
2026-12-03 15:28:10 UTC  CROP  P19 P19_c01.jpg scan_box=627,1992,805,2086 size=700x370
2026-12-03 15:28:11 UTC  CROP  P22 P22_c01.jpg scan_box=468,672,686,803 size=700x421 on=G02
2026-12-03 15:29:29 UTC  CROP  P08 P08_c03.jpg scan_box=1163,708,1394,789 size=700x245
2026-12-03 15:29:29 UTC  CROP  P14 P14_c02.jpg scan_box=913,1601,1520,1692 size=700x105
2026-12-03 15:30:06 UTC  READINGS  places=15 letters=30 seen_sha256=0e63f400d91106b9b75885fbfd7f97c127293b1a1da03d1089c8bb8e209bc044
2026-12-03 15:31:26 UTC  CROP  P22 P22_c02.jpg scan_box=511,165,805,319 size=700x367 on=G01
2026-12-03 15:31:27 UTC  CROP  X01 X01_c01.jpg scan_box=1379,706,1645,846 size=700x368 on=G02
2026-12-03 15:31:27 UTC  CROP  X02 X02_c01.jpg scan_box=921,1603,1488,1689 size=700x106 on=G04
2026-12-03 15:32:47 UTC  APPLY  places=15 changed=7 page_sha256=9e64cb570c376a5079f45f97ea3c1ff5422dfe7fa8bee070000c8d40b384709e answers_sha256=89cd280ceff95a972d7652a662be0b966506c016d84b4e6ead5cdf83b48fb7b5 unknown_commands=0
2026-12-03 15:32:47 UTC  DONE  all conditions hold
```
