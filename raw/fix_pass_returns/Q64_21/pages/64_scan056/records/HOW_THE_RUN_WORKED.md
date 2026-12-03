# How the run worked: Q64_21_64_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_21_64_056

Page: cote 64, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:17 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=44
2026-12-03 14:55:23 UTC  CROP  P02 P02_c01.jpg scan_box=675,58,783,150 size=700x596
2026-12-03 14:55:23 UTC  CROP  P03 P03_c01.jpg scan_box=1035,57,1291,150 size=700x254
2026-12-03 14:55:23 UTC  CROP  P04 P04_c01.jpg scan_box=639,269,836,401 size=700x469
2026-12-03 14:55:24 UTC  CROP  P05 P05_c01.jpg scan_box=314,367,540,505 size=700x427
2026-12-03 14:55:24 UTC  CROP  P08 P08_c01.jpg scan_box=303,508,535,623 size=700x347
2026-12-03 14:55:24 UTC  CROP  P10 P10_c01.jpg scan_box=287,608,567,740 size=700x330
2026-12-03 14:55:24 UTC  CROP  P11 P11_c01.jpg scan_box=1103,615,1246,708 size=700x455
2026-12-03 14:55:25 UTC  CROP  P12 P12_c01.jpg scan_box=628,851,816,923 size=700x268
2026-12-03 14:55:25 UTC  CROP  P14 P14_c01.jpg scan_box=1549,886,1604,941 size=700x700
2026-12-03 14:55:25 UTC  CROP  P15 P15_c01.jpg scan_box=638,1028,747,1124 size=700x617
2026-12-03 14:55:25 UTC  CROP  P24 P24_c01.jpg scan_box=685,1229,965,1336 size=700x268
2026-12-03 14:55:25 UTC  CROP  P26 P26_c01.jpg scan_box=653,1388,985,1486 size=700x207
2026-12-03 14:55:26 UTC  CROP  P28 P28_c01.jpg scan_box=320,1462,622,1587 size=700x290
2026-12-03 14:55:26 UTC  CROP  P29 P29_c01.jpg scan_box=1426,1390,1494,1464 size=643x700
2026-12-03 14:55:26 UTC  CROP  P36 P36_c01.jpg scan_box=1317,1784,1620,1907 size=700x284
2026-12-03 14:55:26 UTC  CROP  P39 P39_c01.jpg scan_box=572,2068,792,2164 size=700x305
2026-12-03 14:55:26 UTC  CROP  P43 P43_c01.jpg scan_box=518,2222,635,2324 size=700x610
2026-12-03 14:55:27 UTC  CROP  P44 P44_c01.jpg scan_box=1051,2188,1207,2285 size=700x435
2026-12-03 14:55:27 UTC  CROP  P45 P45_c01.jpg scan_box=46,454,238,697 size=553x700
2026-12-03 14:55:27 UTC  CROP  P46 P46_c01.jpg scan_box=33,1024,242,1308 size=515x700
2026-12-03 14:55:27 UTC  CROP  P47 P47_c01.jpg scan_box=18,1222,197,1390 size=700x657
2026-12-03 14:55:28 UTC  CROP  P48 P48_c01.jpg scan_box=42,1471,316,1759 size=666x700
2026-12-03 14:56:10 UTC  CROP  P47 P47_c02.jpg scan_box=1368,1445,1661,1611 size=700x397 on=G03
2026-12-03 14:56:10 UTC  CROP  P22 P22_c01.jpg scan_box=319,1232,468,1364 size=700x620 on=G02
2026-12-03 14:57:36 UTC  READINGS  places=29 letters=57 seen_sha256=942d29989f92a7865a509534a076d5422595167acbbdef853b038f6b54db6970
2026-12-03 14:59:13 UTC  CROP  P18 P18_c01.jpg scan_box=1333,995,1423,1086 size=692x700
2026-12-03 14:59:13 UTC  CROP  P21 P21_c01.jpg scan_box=767,1145,973,1231 size=700x292
2026-12-03 14:59:14 UTC  CROP  P22 P22_c02.jpg scan_box=1276,1078,1500,1200 size=700x381 on=G02
2026-12-03 14:59:14 UTC  CROP  P34 P34_c01.jpg scan_box=83,1912,733,2072 size=700x172
2026-12-03 14:59:14 UTC  CROP  P45 P45_c02.jpg scan_box=31,566,176,738 size=590x700 on=page.jpg
2026-12-03 15:01:15 UTC  CROP  P09 P09_c01.jpg scan_box=1539,510,1641,575 size=700x446 on=G01
2026-12-03 15:01:16 UTC  CROP  P48 P48_c02.jpg scan_box=27,2049,459,2285 size=700x382 on=page.jpg
2026-12-03 15:02:17 UTC  CROP  P09 P09_c02.jpg scan_box=1539,458,1647,531 size=700x473 on=G01
2026-12-03 15:04:07 UTC  APPLY  places=29 changed=15 page_sha256=dedd659b01e3a89f6b3065f2d923a1d871230f19e05a4b1e68afbc5283d0b836 answers_sha256=58f97203840ca4156c00626d654f0d2353435c1f0dc59ed8903967716f4e4ac3 unknown_commands=0
2026-12-03 15:04:07 UTC  DONE  all conditions hold
```
