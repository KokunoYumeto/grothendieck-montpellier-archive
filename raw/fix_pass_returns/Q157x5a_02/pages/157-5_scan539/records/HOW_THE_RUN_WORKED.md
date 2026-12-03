# How the run worked: Q157x5a_02_157-5_539

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_02_157-5_539

Page: cote 157-5, scan 539. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:27:32 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 18:28:22 UTC  CROP  P01 P01_c01.jpg scan_box=561,170,1132,275 size=700x129
2026-12-03 18:28:23 UTC  CROP  P02 P02_c01.jpg scan_box=507,379,731,475 size=700x300
2026-12-03 18:28:23 UTC  CROP  P02 P02_c02.jpg scan_box=735,496,1139,613 size=700x203
2026-12-03 18:28:23 UTC  CROP  P02 P02_c03.jpg scan_box=1131,487,1672,610 size=700x159
2026-12-03 18:28:23 UTC  CROP  P04 P04_c01.jpg scan_box=1103,648,1340,783 size=700x399
2026-12-03 18:28:23 UTC  CROP  P05 P05_c01.jpg scan_box=697,774,833,898 size=700x638
2026-12-03 18:28:23 UTC  CROP  P07 P07_c01.jpg scan_box=1195,747,1292,837 size=700x649
2026-12-03 18:28:24 UTC  CROP  P08 P08_c01.jpg scan_box=1342,810,1605,891 size=700x216
2026-12-03 18:28:24 UTC  CROP  P10 P10_c01.jpg scan_box=1367,1064,1496,1172 size=700x586
2026-12-03 18:28:24 UTC  CROP  P12 P12_c01.jpg scan_box=1267,1222,1679,1399 size=700x301
2026-12-03 18:28:24 UTC  CROP  P14 P14_c01.jpg scan_box=1303,1380,1677,1490 size=700x206
2026-12-03 18:28:24 UTC  CROP  P19 P19_c01.jpg scan_box=591,2094,1070,2211 size=700x171
2026-12-03 18:28:25 UTC  CROP  P19 P19_c02.jpg scan_box=1268,2041,1673,2148 size=700x185
2026-12-03 18:28:25 UTC  CROP  X01 X01_c01.jpg scan_box=1097,1176,1414,1293 size=700x258 on=G02
2026-12-03 18:28:25 UTC  CROP  P15 P15_c01.jpg scan_box=948,1499,1274,1630 size=700x281 on=G03
2026-12-03 18:29:26 UTC  READINGS  places=10 letters=10 seen_sha256=1c921d292afde1c972bbf82c9a6be98301c9e6843aef996e70a481a5f309a56c
2026-12-03 18:31:47 UTC  CROP  X02 X02_c01.jpg scan_box=753,1465,875,1531 size=700x379 on=G03
2026-12-03 18:34:48 UTC  APPLY  places=10 changed=10 page_sha256=0b8911088f41434e6747266d5afb9237845172718dccb462467ed8014f1bddc7 answers_sha256=f7a54d9d471abfa5d8dc86313c1765d529eb14256f44d98c3f4aed5a51401067 unknown_commands=0
2026-12-03 18:34:48 UTC  DONE  all conditions hold
2026-12-03 18:35:22 UTC  DONE  all conditions hold
```
