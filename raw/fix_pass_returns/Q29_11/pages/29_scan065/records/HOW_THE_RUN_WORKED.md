# How the run worked: Q29_11_29_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_11_29_065

Page: cote 29, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:02 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=11
2026-12-03 14:58:36 UTC  CROP  P01 P01_c01.jpg scan_box=384,163,469,245 size=700x675
2026-12-03 14:58:36 UTC  CROP  P02 P02_c01.jpg scan_box=121,740,243,940 size=427x700 on=page.jpg
2026-12-03 14:58:36 UTC  CROP  P03 P03_c01.jpg scan_box=227,697,306,999 size=183x700 on=page.jpg
2026-12-03 14:58:37 UTC  CROP  P04 P04_c01.jpg scan_box=543,390,722,469 size=700x309
2026-12-03 14:58:37 UTC  CROP  P04 P04_c02.jpg scan_box=701,390,971,469 size=700x205
2026-12-03 14:58:37 UTC  CROP  P05 P05_c01.jpg scan_box=766,481,863,658 size=384x700
2026-12-03 14:58:37 UTC  CROP  P06 P06_c01.jpg scan_box=1055,946,1297,1153 size=700x599
2026-12-03 14:58:37 UTC  CROP  P06 P06_c02.jpg scan_box=1304,972,1565,1042 size=700x188
2026-12-03 14:58:38 UTC  CROP  P06 P06_c03.jpg scan_box=1298,1063,1571,1156 size=700x238
2026-12-03 14:58:38 UTC  CROP  P07 P07_c01.jpg scan_box=54,1180,239,1313 size=700x503
2026-12-03 14:58:38 UTC  CROP  P07 P07_c02.jpg scan_box=176,1420,247,1502 size=606x700
2026-12-03 14:58:38 UTC  CROP  P08 P08_c01.jpg scan_box=495,1075,660,1268 size=598x700
2026-12-03 14:58:38 UTC  CROP  P08 P08_c02.jpg scan_box=498,1341,590,1475 size=481x700
2026-12-03 14:58:39 UTC  CROP  P09 P09_c01.jpg scan_box=723,1539,993,1704 size=700x428 on=G04
2026-12-03 14:58:39 UTC  CROP  P10 P10_c01.jpg scan_box=1134,1348,1478,1434 size=700x175 on=G03
2026-12-03 14:58:39 UTC  CROP  P11 P11_c01.jpg scan_box=313,1532,427,1605 size=700x448
2026-12-03 14:58:39 UTC  CROP  P11 P11_c02.jpg scan_box=407,1474,519,1544 size=700x438
2026-12-03 14:58:39 UTC  CROP  P12 P12_c01.jpg scan_box=475,1529,601,1601 size=700x400
2026-12-03 14:58:40 UTC  CROP  P13 P13_c01.jpg scan_box=195,1892,470,1976 size=700x214
2026-12-03 14:58:40 UTC  CROP  P13 P13_c02.jpg scan_box=446,1889,722,1974 size=700x216
2026-12-03 14:58:40 UTC  CROP  P14 P14_c01.jpg scan_box=1337,78,1628,219 size=700x339
2026-12-03 14:59:30 UTC  READINGS  places=14 letters=28 seen_sha256=c63eb3f548084a856305300f216302b10789e5f16b8fe458c455d2f71fb5be11
2026-12-03 15:00:58 UTC  CROP  P02 P02_c02.jpg scan_box=1353,86,1467,204 size=676x700 on=page.jpg
2026-12-03 15:00:59 UTC  CROP  P03 P03_c02.jpg scan_box=1494,86,1616,204 size=700x677 on=page.jpg
2026-12-03 15:00:59 UTC  CROP  P12 P12_c02.jpg scan_box=357,1743,541,1832 size=700x339 on=G05
2026-12-03 15:00:59 UTC  CROP  P14 P14_c02.jpg scan_box=290,1464,616,1610 size=700x313
2026-12-03 15:02:14 UTC  CROP  X01 X01_c01.jpg scan_box=1349,82,1616,219 size=700x359 on=page.jpg
2026-12-03 15:02:14 UTC  CROP  X02 X02_c01.jpg scan_box=1357,94,1467,204 size=700x700 on=page.jpg
2026-12-03 15:02:15 UTC  CROP  X03 X03_c01.jpg scan_box=1416,78,1620,212 size=700x460 on=page.jpg
2026-12-03 15:03:17 UTC  APPLY  places=14 changed=10 page_sha256=da2e591693874e354eb3d1d0ebaac6440d598c9ffd9c97611b12f674c07f2c61 answers_sha256=431edd7a1ebf6f3c21b6de3187dcceb76abb47a38368208d7994d3002a60d4d4 unknown_commands=0
2026-12-03 15:03:18 UTC  DONE  all conditions hold
```
