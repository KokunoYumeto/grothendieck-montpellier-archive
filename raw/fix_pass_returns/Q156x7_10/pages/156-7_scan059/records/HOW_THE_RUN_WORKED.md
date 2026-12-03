# How the run worked: Q156x7_10_156-7_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_10_156-7_059

Page: cote 156-7, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 09:32:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:21:23 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=21
2026-12-03 09:22:28 UTC  CROP  P01 P01_c01.jpg scan_box=1107,155,1185,219 size=700x574
2026-12-03 09:22:28 UTC  CROP  P02 P02_c01.jpg scan_box=1199,444,1576,522 size=700x145
2026-12-03 09:22:29 UTC  CROP  P04 P04_c01.jpg scan_box=1056,537,1255,610 size=700x257
2026-12-03 09:22:29 UTC  CROP  P05 P05_c01.jpg scan_box=906,704,1012,785 size=700x535
2026-12-03 09:22:29 UTC  CROP  P07 P07_c01.jpg scan_box=441,962,1023,1093 size=700x158
2026-12-03 09:22:29 UTC  CROP  P08 P08_c01.jpg scan_box=330,1456,474,1543 size=700x423
2026-12-03 09:22:29 UTC  CROP  P09 P09_c01.jpg scan_box=1289,1457,1657,1551 size=700x179
2026-12-03 09:22:29 UTC  CROP  P10 P10_c01.jpg scan_box=1300,1553,1445,1637 size=700x406
2026-12-03 09:22:30 UTC  CROP  P11 P11_c01.jpg scan_box=1352,1646,1590,1740 size=700x276
2026-12-03 09:22:30 UTC  CROP  P12 P12_c01.jpg scan_box=303,1745,984,1864 size=700x122
2026-12-03 09:22:30 UTC  CROP  P13 P13_c01.jpg scan_box=964,1726,1344,1829 size=700x190
2026-12-03 09:22:30 UTC  CROP  P14 P14_c01.jpg scan_box=942,1830,1052,1903 size=700x465
2026-12-03 09:22:30 UTC  CROP  P15 P15_c01.jpg scan_box=1118,1884,1284,1976 size=700x388
2026-12-03 09:22:30 UTC  CROP  P15 P15_c02.jpg scan_box=1319,1863,1502,1951 size=700x337
2026-12-03 09:22:30 UTC  CROP  P16 P16_c01.jpg scan_box=835,1967,1026,2055 size=700x323
2026-12-03 09:22:31 UTC  CROP  P17 P17_c01.jpg scan_box=339,2073,562,2168 size=700x298
2026-12-03 09:22:31 UTC  CROP  P18 P18_c01.jpg scan_box=750,2052,915,2114 size=700x263
2026-12-03 09:22:31 UTC  CROP  P21 P21_c01.jpg scan_box=891,2099,959,2188 size=535x700
2026-12-03 09:23:59 UTC  READINGS  places=21 letters=40 seen_sha256=8c417c02f01922b15b9ba3fe4129eda5c98abed835fb8f8eecfaaa30eb966939
2026-12-03 09:26:36 UTC  CROP  P09 P09_c02.jpg scan_box=1308,1469,1531,1515 size=700x144
2026-12-03 09:26:36 UTC  CROP  P13 P13_c02.jpg scan_box=956,1744,1126,1802 size=700x239
2026-12-03 09:26:36 UTC  CROP  X01 X01_c01.jpg scan_box=641,1745,957,1828 size=700x184 on=G05
2026-12-03 09:26:37 UTC  CROP  X02 X02_c01.jpg scan_box=1047,1966,1320,2043 size=700x197 on=G06
2026-12-03 09:26:37 UTC  CROP  P18 P18_c02.jpg scan_box=823,2043,904,2107 size=700x553
2026-12-03 09:28:31 UTC  CROP  P09 P09_c03.jpg scan_box=1504,1462,1652,1542 size=700x378
2026-12-03 09:28:31 UTC  CROP  X03 X03_c01.jpg scan_box=1059,1721,1343,1810 size=700x219 on=G05
2026-12-03 09:32:14 UTC  APPLY  places=21 changed=17 page_sha256=37e44e3c2787de26ef93fe246ff66213d2a301b7fac4ce89fd61f3d95a692e28 answers_sha256=1a41f467573f88bb78e99c8738db7a8d89414bf4f21ecd3a8d483c986399e2a5 unknown_commands=0
2026-12-03 09:32:14 UTC  DONE  all conditions hold
2026-12-03 09:32:45 UTC  DONE  all conditions hold
```
