# How the run worked: Q134x3_15_134-3_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_15_134-3_042

Page: cote 134-3, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:13:00 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=50
2026-12-03 16:14:11 UTC  CROP  P04 P04_c01.jpg scan_box=1526,163,1608,218 size=700x470
2026-12-03 16:14:12 UTC  CROP  P07 P07_c01.jpg scan_box=529,443,705,508 size=700x259
2026-12-03 16:14:12 UTC  CROP  P07 P07_c02.jpg scan_box=1293,447,1389,517 size=700x510
2026-12-03 16:14:12 UTC  CROP  P10 P10_c01.jpg scan_box=857,570,941,628 size=700x483
2026-12-03 16:14:12 UTC  CROP  P11 P11_c01.jpg scan_box=875,671,941,725 size=700x573
2026-12-03 16:14:12 UTC  CROP  P18 P18_c01.jpg scan_box=1214,884,1296,940 size=700x478
2026-12-03 16:14:13 UTC  CROP  P19 P19_c01.jpg scan_box=654,944,713,995 size=700x605
2026-12-03 16:14:13 UTC  CROP  P25 P25_c01.jpg scan_box=1141,1095,1235,1157 size=700x462
2026-12-03 16:14:13 UTC  CROP  P34 P34_c01.jpg scan_box=273,1301,428,1391 size=700x406
2026-12-03 16:14:13 UTC  CROP  P36 P36_c01.jpg scan_box=564,1527,660,1600 size=700x532
2026-12-03 16:14:13 UTC  CROP  P38 P38_c01.jpg scan_box=376,1703,445,1755 size=700x528
2026-12-03 16:14:14 UTC  CROP  P41 P41_c01.jpg scan_box=1550,1751,1620,1805 size=700x540
2026-12-03 16:14:14 UTC  CROP  P44 P44_c01.jpg scan_box=1082,1855,1127,1906 size=618x700
2026-12-03 16:14:14 UTC  CROP  P45 P45_c01.jpg scan_box=183,1908,265,1959 size=700x435
2026-12-03 16:14:14 UTC  CROP  P46 P46_c01.jpg scan_box=316,1910,420,1966 size=700x377
2026-12-03 16:14:14 UTC  CROP  P48 P48_c01.jpg scan_box=1413,1954,1536,2029 size=700x427
2026-12-03 16:14:14 UTC  CROP  P49 P49_c01.jpg scan_box=604,2018,669,2072 size=700x582
2026-12-03 16:14:15 UTC  CROP  P50 P50_c01.jpg scan_box=1230,2011,1335,2071 size=700x400
2026-12-03 16:16:42 UTC  READINGS  places=17 letters=17 seen_sha256=402fd2415d115a85bc925a232f530cd49dcf4435341c79019fcac20f1c5de795
2026-12-03 16:19:17 UTC  CROP  X01 X01_c01.jpg scan_box=961,625,1118,678 size=700x236 on=G03
2026-12-03 16:19:17 UTC  CROP  P46 P46_c02.jpg scan_box=407,777,602,839 size=700x223 on=G03
2026-12-03 16:19:17 UTC  CROP  X02 X02_c01.jpg scan_box=1080,1098,1143,1158 size=700x667 on=G04
2026-12-03 16:19:18 UTC  CROP  X03 X03_c01.jpg scan_box=479,1148,590,1216 size=700x429 on=G05
2026-12-03 16:19:18 UTC  CROP  X04 X04_c01.jpg scan_box=568,1834,866,1920 size=700x202 on=G07
2026-12-03 16:23:23 UTC  APPLY  places=17 changed=23 page_sha256=feeb17b85430dd31e348ef0235ccfc3c3e14b2088472fbc730e4b434e70ac1cf answers_sha256=454ca78f9a5d711e6dca10ba841cb9f59d7709ff17d687f89edae8ad269a5e82 unknown_commands=0
2026-12-03 16:23:23 UTC  DONE  all conditions hold
2026-12-03 16:24:14 UTC  DONE  all conditions hold
```
