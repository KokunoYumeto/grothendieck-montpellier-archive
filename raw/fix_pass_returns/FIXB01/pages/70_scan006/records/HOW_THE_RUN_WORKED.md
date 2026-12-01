# How the run worked: FIXB01_70_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_006

Page: cote 70, scan 6. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 7 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:04:17 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=0
2026-12-01 11:04:46 UTC  CROP  P01 P01_c01.jpg scan_box=1189,106,1656,213 size=700x160
2026-12-01 11:04:47 UTC  CROP  P02 P02_c01.jpg scan_box=1252,210,1509,322 size=700x305
2026-12-01 11:04:47 UTC  CROP  P03 P03_c01.jpg scan_box=256,367,484,458 size=700x279
2026-12-01 11:04:48 UTC  CROP  P04 P04_c01.jpg scan_box=435,507,559,571 size=700x361
2026-12-01 11:04:49 UTC  CROP  P05 P05_c01.jpg scan_box=604,470,716,555 size=700x531
2026-12-01 11:04:49 UTC  CROP  P06 P06_c01.jpg scan_box=1313,464,1601,558 size=700x228
2026-12-01 11:04:50 UTC  CROP  P07 P07_c01.jpg scan_box=1558,485,1679,604 size=700x688
2026-12-01 11:04:50 UTC  CROP  P08 P08_c01.jpg scan_box=1055,655,1451,756 size=700x179
2026-12-01 11:05:01 UTC  CROP  P06 P06_c02.jpg scan_box=253,585,644,677 size=700x165
2026-12-01 11:05:01 UTC  CROP  P09 P09_c01.jpg scan_box=1402,710,1565,787 size=700x331
2026-12-01 11:05:02 UTC  CROP  P10 P10_c01.jpg scan_box=588,837,814,918 size=700x251 on=G01
2026-12-01 11:05:02 UTC  CROP  P11 P11_c01.jpg scan_box=1024,1019,1413,1101 size=700x148
2026-12-01 11:05:03 UTC  CROP  P12 P12_c01.jpg scan_box=1402,954,1529,1096 size=626x700
2026-12-01 11:05:03 UTC  CROP  P13 P13_c01.jpg scan_box=522,1305,950,1430 size=700x204 on=page.jpg
2026-12-01 11:05:04 UTC  CROP  P13 P13_c02.jpg scan_box=897,1297,1588,1410 size=700x114 on=page.jpg
2026-12-01 11:05:04 UTC  CROP  P14 P14_c01.jpg scan_box=1111,1583,1447,1642 size=700x123
2026-12-01 11:05:15 UTC  CROP  P13 P13_c03.jpg scan_box=953,1385,1604,1481 size=700x103 on=page.jpg
2026-12-01 11:05:16 UTC  CROP  P13 P13_c04.jpg scan_box=498,1513,738,1585 size=700x210 on=page.jpg
2026-12-01 11:05:16 UTC  CROP  P15 P15_c01.jpg scan_box=386,1739,685,1796 size=700x133 on=G05
2026-12-01 11:05:17 UTC  CROP  P15 P15_c02.jpg scan_box=673,1737,1255,1797 size=700x72 on=G05
2026-12-01 11:05:17 UTC  CROP  P16 P16_c01.jpg scan_box=272,1821,616,1902 size=700x165
2026-12-01 11:05:17 UTC  CROP  P17 P17_c01.jpg scan_box=569,1848,847,1935 size=700x219
2026-12-01 11:05:18 UTC  CROP  P18 P18_c01.jpg scan_box=858,1839,994,1913 size=700x381
2026-12-01 11:05:18 UTC  CROP  P19 P19_c01.jpg scan_box=1000,1799,1354,1939 size=700x277
2026-12-01 11:05:19 UTC  CROP  P20 P20_c01.jpg scan_box=1303,1787,1525,1859 size=700x227
2026-12-01 11:05:28 UTC  CROP  P20 P20_c02.jpg scan_box=271,1959,959,2023 size=700x65
2026-12-01 11:05:29 UTC  CROP  P21 P21_c01.jpg scan_box=734,2010,1030,2124 size=700x270 on=G06
2026-12-01 11:05:29 UTC  CROP  P21 P21_c02.jpg scan_box=273,2153,451,2250 size=700x381 on=G06
2026-12-01 11:05:30 UTC  CROP  P21 P21_c03.jpg scan_box=511,2158,747,2257 size=700x294 on=G06
2026-12-01 11:05:30 UTC  CROP  P21 P21_c04.jpg scan_box=845,2117,1219,2227 size=700x206 on=G06
2026-12-01 11:05:31 UTC  CROP  P22 P22_c01.jpg scan_box=259,2260,556,2347 size=700x205 on=G06
2026-12-01 11:05:31 UTC  CROP  P23 P23_c01.jpg scan_box=564,2258,869,2342 size=700x193 on=G06
2026-12-01 11:05:57 UTC  READINGS  places=23 letters=42 seen_sha256=c6c98a9966c43f99dadd843473d449b0c8ab30264cc4a7e6566cd7b3f54ab529
2026-12-01 11:06:17 UTC  CROP  P07 P07_c02.jpg scan_box=1417,557,1664,672 size=700x326
2026-12-01 11:06:17 UTC  CROP  P22 P22_c02.jpg scan_box=1235,2133,1435,2222 size=700x312 on=G06
2026-12-01 11:06:18 UTC  CROP  P23 P23_c02.jpg scan_box=689,2259,862,2319 size=700x243 on=G06
2026-12-01 11:06:18 UTC  CROP  P03 P03_c02.jpg scan_box=394,366,477,447 size=700x683
2026-12-01 11:07:00 UTC  APPLY  places=23 changed=5 page_sha256=b42eea314b02bf6038223deccf9214bcb27f2d82a56790487d74d1a2bd837af3 answers_sha256=7e2ddb6c98ef26c38c309ee8ca9f5e6e4df3d4388f38e7baebffbf48f2605541 unknown_commands=0
2026-12-01 11:07:13 UTC  DONE  all conditions hold
2026-12-01 11:36:38 UTC  DONE  all conditions hold
```
