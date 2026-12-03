# How the run worked: Q28_01_28_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_01_28_003

Page: cote 28, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:07:59 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=23
2026-12-03 14:08:59 UTC  CROP  P01 P01_c01.jpg scan_box=378,48,572,157 size=700x393
2026-12-03 14:09:00 UTC  CROP  P01 P01_c02.jpg scan_box=581,79,838,182 size=700x281
2026-12-03 14:09:00 UTC  CROP  P02 P02_c01.jpg scan_box=1029,275,1434,452 size=700x306
2026-12-03 14:09:00 UTC  CROP  P03 P03_c01.jpg scan_box=238,470,520,556 size=700x213
2026-12-03 14:09:00 UTC  CROP  P05 P05_c01.jpg scan_box=487,544,949,651 size=700x162
2026-12-03 14:09:00 UTC  CROP  P06 P06_c01.jpg scan_box=1023,726,1347,817 size=700x197
2026-12-03 14:09:00 UTC  CROP  P08 P08_c01.jpg scan_box=843,867,1065,952 size=700x268
2026-12-03 14:09:00 UTC  CROP  P09 P09_c01.jpg scan_box=618,947,1078,1047 size=700x152
2026-12-03 14:09:01 UTC  CROP  P10 P10_c01.jpg scan_box=375,1159,566,1263 size=700x381
2026-12-03 14:09:01 UTC  CROP  P11 P11_c01.jpg scan_box=1317,1208,1641,1282 size=700x160
2026-12-03 14:09:01 UTC  CROP  P12 P12_c01.jpg scan_box=457,1275,599,1365 size=700x444
2026-12-03 14:09:01 UTC  CROP  P13 P13_c01.jpg scan_box=1103,1278,1226,1391 size=700x643
2026-12-03 14:09:01 UTC  CROP  P13 P13_c02.jpg scan_box=985,1389,1388,1542 size=700x266
2026-12-03 14:09:01 UTC  CROP  P14 P14_c01.jpg scan_box=432,1663,625,1732 size=700x250
2026-12-03 14:09:01 UTC  CROP  P15 P15_c01.jpg scan_box=691,1650,840,1732 size=700x385
2026-12-03 14:09:02 UTC  CROP  P16 P16_c01.jpg scan_box=942,1604,1093,1709 size=700x487
2026-12-03 14:09:02 UTC  CROP  P17 P17_c01.jpg scan_box=1089,1599,1226,1689 size=700x460
2026-12-03 14:09:02 UTC  CROP  P18 P18_c01.jpg scan_box=1415,1594,1542,1679 size=700x469
2026-12-03 14:09:02 UTC  CROP  P19 P19_c01.jpg scan_box=1528,1579,1663,1678 size=700x513
2026-12-03 14:09:02 UTC  CROP  P20 P20_c01.jpg scan_box=517,1794,769,1884 size=700x250
2026-12-03 14:09:02 UTC  CROP  P21 P21_c01.jpg scan_box=1183,1757,1322,1852 size=700x478
2026-12-03 14:09:02 UTC  CROP  P22 P22_c01.jpg scan_box=385,1892,530,1964 size=700x348
2026-12-03 14:09:03 UTC  CROP  P23 P23_c01.jpg scan_box=613,1873,867,1968 size=700x262
2026-12-03 14:09:03 UTC  CROP  P23 P23_c02.jpg scan_box=856,1867,1147,1971 size=700x250
2026-12-03 14:09:50 UTC  CROP  P01 P01_c03.jpg scan_box=269,165,454,252 size=700x329 on=G02
2026-12-03 14:09:50 UTC  CROP  P05 P05_c02.jpg scan_box=480,647,606,743 size=700x533 on=G03
2026-12-03 14:09:50 UTC  CROP  P09 P09_c02.jpg scan_box=580,1039,790,1178 size=700x463
2026-12-03 14:09:50 UTC  CROP  P13 P13_c03.jpg scan_box=362,1466,558,1626 size=700x571
2026-12-03 14:10:50 UTC  READINGS  places=23 letters=45 seen_sha256=c9371c6babba3cafad093fbc3810328a6a478ee37ff2100299b45ef0a64fdc9b
2026-12-03 14:13:34 UTC  APPLY  places=23 changed=6 page_sha256=fc6125980773b0b258987b8f36cd4780c8cd52624cf82b6146ea5bd5770b485f answers_sha256=2e25172217e3ceab46742cb2d08735504886cf7c2081945127d680c89c535540 unknown_commands=0
2026-12-03 14:13:34 UTC  DONE  all conditions hold
```
