# How the run worked: Q156x7_07_156-7_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_07_156-7_042

Page: cote 156-7, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 12:03:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:58:48 UTC  PLACES  places=20 pictures=5 his=2 placed_by_map=28
2026-12-03 12:00:09 UTC  CROP  P01 P01_c01.jpg scan_box=1424,176,1599,243 size=700x268
2026-12-03 12:00:09 UTC  CROP  P01 P01_c02.jpg scan_box=1078,237,1250,309 size=700x293
2026-12-03 12:00:09 UTC  CROP  P06 P06_c01.jpg scan_box=728,922,864,1007 size=700x438
2026-12-03 12:00:09 UTC  CROP  P07 P07_c01.jpg scan_box=1026,917,1363,1004 size=700x181
2026-12-03 12:00:09 UTC  CROP  P08 P08_c01.jpg scan_box=311,1021,507,1132 size=700x396
2026-12-03 12:00:09 UTC  CROP  P08 P08_c02.jpg scan_box=814,1105,1029,1189 size=700x273
2026-12-03 12:00:09 UTC  CROP  P09 P09_c01.jpg scan_box=639,1218,916,1290 size=700x182
2026-12-03 12:00:10 UTC  CROP  P10 P10_c01.jpg scan_box=1194,1186,1359,1270 size=700x356
2026-12-03 12:00:10 UTC  CROP  P11 P11_c01.jpg scan_box=548,1416,609,1490 size=577x700
2026-12-03 12:00:10 UTC  CROP  P12 P12_c01.jpg scan_box=1088,1464,1340,1551 size=700x242
2026-12-03 12:00:10 UTC  CROP  P13 P13_c01.jpg scan_box=348,1560,461,1665 size=700x650
2026-12-03 12:00:10 UTC  CROP  P15 P15_c01.jpg scan_box=1540,1546,1647,1620 size=700x484
2026-12-03 12:00:10 UTC  CROP  P16 P16_c01.jpg scan_box=593,1644,715,1711 size=700x384
2026-12-03 12:00:10 UTC  CROP  P17 P17_c01.jpg scan_box=662,1686,1207,1766 size=700x103
2026-12-03 12:00:11 UTC  CROP  P17 P17_c02.jpg scan_box=1193,1686,1652,1766 size=700x122
2026-12-03 12:00:11 UTC  CROP  P18 P18_c01.jpg scan_box=834,1748,1193,1879 size=700x255
2026-12-03 12:00:11 UTC  CROP  P18 P18_c02.jpg scan_box=390,1935,769,2023 size=700x163
2026-12-03 12:00:11 UTC  CROP  P22 P22_c01.jpg scan_box=1301,1973,1414,2039 size=700x409
2026-12-03 12:00:11 UTC  CROP  P28 P28_c01.jpg scan_box=739,2191,818,2263 size=700x638
2026-12-03 12:00:11 UTC  CROP  P29 P29_c01.jpg scan_box=27,111,324,571 size=452x700 on=page.jpg
2026-12-03 12:00:12 UTC  CROP  P31 P31_c01.jpg scan_box=27,1422,352,1590 size=700x362 on=page.jpg
2026-12-03 12:00:12 UTC  CROP  P32 P32_c01.jpg scan_box=31,1090,312,1318 size=700x568 on=page.jpg
2026-12-03 12:00:45 UTC  CROP  P17 P17_c03.jpg scan_box=357,1712,740,1808 size=700x175
2026-12-03 12:01:35 UTC  READINGS  places=20 letters=33 seen_sha256=899adece189d3ec507c4bacc00c02037869d1c047d2dcb148457123299f37780
2026-12-03 12:03:33 UTC  APPLY  places=20 changed=12 page_sha256=8e5db0cfaf6e86b17e37e0502fe6f500f65e72fddf3d5bab680c9c2fa3814cc3 answers_sha256=0ff7dc7a8e6572ee6c17409a68c12e575ba309cb96476c74aa3b1c459ddd5c91 unknown_commands=0
2026-12-03 12:03:33 UTC  DONE  all conditions hold
```
