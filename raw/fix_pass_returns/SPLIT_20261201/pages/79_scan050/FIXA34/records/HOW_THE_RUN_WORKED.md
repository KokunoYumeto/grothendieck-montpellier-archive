# How the run worked: FIXA34_79_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA34_79_050

Page: cote 79, scan 50. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:20:26 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-01 15:20:41 UTC  CROP  P01 P01_c01.jpg scan_box=737,122,905,210 size=700x367
2026-12-01 15:20:41 UTC  CROP  P02 P02_c01.jpg scan_box=1176,158,1249,229 size=700x681
2026-12-01 15:20:41 UTC  CROP  P04 P04_c01.jpg scan_box=1487,431,1595,515 size=700x544
2026-12-01 15:20:41 UTC  CROP  P06 P06_c01.jpg scan_box=682,978,787,1085 size=687x700
2026-12-01 15:20:41 UTC  CROP  P07 P07_c01.jpg scan_box=794,970,911,1073 size=700x616
2026-12-01 15:20:41 UTC  CROP  P08 P08_c01.jpg scan_box=535,1107,826,1220 size=700x272
2026-12-01 15:20:41 UTC  CROP  P08 P08_c02.jpg scan_box=969,1028,1454,1188 size=700x231
2026-12-01 15:20:41 UTC  CROP  P09 P09_c01.jpg scan_box=577,1324,1046,1447 size=700x184
2026-12-01 15:20:41 UTC  CROP  P09 P09_c02.jpg scan_box=1349,1284,1574,1381 size=700x302
2026-12-01 15:20:41 UTC  CROP  P11 P11_c01.jpg scan_box=490,1550,1053,1673 size=700x153
2026-12-01 15:20:41 UTC  CROP  P11 P11_c02.jpg scan_box=1136,1493,1500,1621 size=700x246
2026-12-01 15:20:41 UTC  CROP  P11 P11_c03.jpg scan_box=627,1621,980,1761 size=700x278
2026-12-01 15:20:41 UTC  CROP  P11 P11_c04.jpg scan_box=973,1609,1325,1734 size=700x249
2026-12-01 15:20:41 UTC  CROP  P11 P11_c05.jpg scan_box=1359,1584,1654,1713 size=700x306
2026-12-01 15:20:41 UTC  CROP  P12 P12_c01.jpg scan_box=1235,1708,1611,1809 size=700x188
2026-12-01 15:20:41 UTC  CROP  P12 P12_c02.jpg scan_box=266,1902,510,2032 size=700x373
2026-12-01 15:20:41 UTC  CROP  P13 P13_c01.jpg scan_box=417,1870,553,1967 size=700x499
2026-12-01 15:20:41 UTC  CROP  P15 P15_c01.jpg scan_box=643,2049,892,2146 size=700x273
2026-12-01 15:20:41 UTC  CROP  P15 P15_c02.jpg scan_box=564,2135,833,2243 size=700x281
2026-12-01 15:20:41 UTC  CROP  P15 P15_c03.jpg scan_box=910,2091,1207,2215 size=700x292
2026-12-01 15:20:41 UTC  CROP  P15 P15_c04.jpg scan_box=1354,2093,1647,2205 size=700x268
2026-12-01 15:20:41 UTC  CROP  P15 P15_c05.jpg scan_box=1313,2196,1572,2294 size=700x265
2026-12-01 15:20:42 UTC  CROP  P15 P15_c06.jpg scan_box=801,2221,980,2298 size=700x301
2026-12-01 15:23:52 UTC  READINGS  places=11 letters=17 seen_sha256=20e16c911356a3cb6dc25ceeab40b4acf6706957e9d881b43b2397399f30950e
2026-12-01 15:24:59 UTC  CROP  P11 P11_c06.jpg scan_box=711,1666,801,1749 size=700x646
2026-12-01 15:24:59 UTC  CROP  P11 P11_c07.jpg scan_box=1060,1627,1150,1703 size=700x591
2026-12-01 15:24:59 UTC  CROP  P12 P12_c03.jpg scan_box=269,1931,514,1988 size=700x163
2026-12-01 15:24:59 UTC  CROP  P15 P15_c07.jpg scan_box=568,2155,671,2229 size=700x503
2026-12-01 15:25:45 UTC  CROP  P11 P11_c08.jpg scan_box=649,1674,709,1747 size=575x700
2026-12-01 15:25:45 UTC  CROP  P06 P06_c02.jpg scan_box=693,1002,774,1065 size=700x544
2026-12-01 15:26:42 UTC  APPLY  places=11 changed=6 page_sha256=51c4fd3346b879b4167278a723b9c32811d22eb8a141e9a239b80e33fcd714fe answers_sha256=14a863d3fa6a5d807771944022064f784b7940d9b4ed18d182226bfa21fcd612 unknown_commands=0
2026-12-01 15:26:42 UTC  DONE  all conditions hold
2026-12-01 15:44:16 UTC  DONE  all conditions hold
```
