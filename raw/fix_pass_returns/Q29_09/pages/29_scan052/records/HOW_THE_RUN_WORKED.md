# How the run worked: Q29_09_29_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_09_29_052

Page: cote 29, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 14:35:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 7 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:29:17 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=22
2026-12-03 14:30:53 UTC  CROP  P01 P01_c01.jpg scan_box=201,59,475,139 size=700x204
2026-12-03 14:30:53 UTC  CROP  P03 P03_c01.jpg scan_box=414,443,729,525 size=700x182
2026-12-03 14:30:53 UTC  CROP  P04 P04_c01.jpg scan_box=1200,526,1295,594 size=700x501
2026-12-03 14:30:53 UTC  CROP  P05 P05_c01.jpg scan_box=1383,464,1663,597 size=700x332
2026-12-03 14:30:53 UTC  CROP  P06 P06_c01.jpg scan_box=213,651,534,762 size=700x242 on=page.jpg
2026-12-03 14:30:53 UTC  CROP  P07 P07_c01.jpg scan_box=837,853,1096,922 size=700x186
2026-12-03 14:30:53 UTC  CROP  P08 P08_c01.jpg scan_box=738,967,1062,1050 size=700x179
2026-12-03 14:30:54 UTC  CROP  P08 P08_c02.jpg scan_box=1074,955,1481,1068 size=700x194
2026-12-03 14:30:54 UTC  CROP  P09 P09_c01.jpg scan_box=273,1089,732,1167 size=700x119
2026-12-03 14:30:54 UTC  CROP  P10 P10_c01.jpg scan_box=1005,1062,1355,1161 size=700x198
2026-12-03 14:30:54 UTC  CROP  P13 P13_c01.jpg scan_box=442,1352,1024,1472 size=700x144
2026-12-03 14:30:54 UTC  CROP  P14 P14_c01.jpg scan_box=617,1512,921,1630 size=700x272
2026-12-03 14:30:54 UTC  CROP  P15 P15_c01.jpg scan_box=1495,1465,1669,1574 size=700x439
2026-12-03 14:30:55 UTC  CROP  P18 P18_c01.jpg scan_box=310,1812,950,1985 size=700x189
2026-12-03 14:30:55 UTC  CROP  P19 P19_c01.jpg scan_box=678,1887,808,1981 size=700x506
2026-12-03 14:30:55 UTC  CROP  P20 P20_c01.jpg scan_box=1051,1849,1239,1925 size=700x283
2026-12-03 14:30:55 UTC  CROP  P21 P21_c01.jpg scan_box=332,1981,447,2061 size=700x487
2026-12-03 14:30:55 UTC  CROP  P22 P22_c01.jpg scan_box=1020,1950,1661,2041 size=700x99
2026-12-03 14:30:55 UTC  CROP  P24 P24_c01.jpg scan_box=45,19,149,111 size=700x619
2026-12-03 14:30:56 UTC  CROP  P25 P25_c01.jpg scan_box=26,2028,133,2127 size=700x648
2026-12-03 14:32:26 UTC  READINGS  places=20 letters=40 seen_sha256=ddca26059db39ec8193367841477fa5a004af94634c30a41d127883de4c6b347
2026-12-03 14:33:29 UTC  CROP  P07 P07_c02.jpg scan_box=627,829,981,884 size=700x109
2026-12-03 14:33:29 UTC  CROP  P13 P13_c02.jpg scan_box=669,1386,743,1449 size=700x596
2026-12-03 14:35:01 UTC  APPLY  places=20 changed=9 page_sha256=49e7819f8f5f52e4a1daa524b6f69b4aa215a9e483170bfea04723c043cf41e0 answers_sha256=4133baa117edaf17d1a4d8ffeb274c37826e2cdd34404dae3ba62adb7ee9bc86 unknown_commands=0
2026-12-03 14:35:01 UTC  DONE  all conditions hold
```
