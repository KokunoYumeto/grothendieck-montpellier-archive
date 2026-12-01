# How the run worked: FIXA72_83_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA72_83_155

Page: cote 83, scan 155. Written by tools/done.py from out/progress.log, 2026-12-01 10:59:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:55:57 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=0
2026-12-01 10:56:17 UTC  CROP  P01 P01_c01.jpg scan_box=654,45,888,148 size=700x308
2026-12-01 10:56:17 UTC  CROP  P02 P02_c01.jpg scan_box=246,253,636,348 size=700x171
2026-12-01 10:56:17 UTC  CROP  P03 P03_c01.jpg scan_box=279,426,577,559 size=700x312
2026-12-01 10:56:17 UTC  CROP  P04 P04_c01.jpg scan_box=732,447,1112,544 size=700x179
2026-12-01 10:56:17 UTC  CROP  P05 P05_c01.jpg scan_box=1082,616,1608,749 size=700x177
2026-12-01 10:56:17 UTC  CROP  P06 P06_c01.jpg scan_box=634,786,922,886 size=700x243
2026-12-01 10:56:17 UTC  CROP  P06 P06_c02.jpg scan_box=929,766,1288,871 size=700x205
2026-12-01 10:56:17 UTC  CROP  P06 P06_c03.jpg scan_box=1333,757,1645,846 size=700x200
2026-12-01 10:56:17 UTC  CROP  P07 P07_c01.jpg scan_box=736,846,1329,950 size=700x123
2026-12-01 10:56:17 UTC  CROP  P08 P08_c01.jpg scan_box=1118,904,1345,995 size=700x281
2026-12-01 10:56:17 UTC  CROP  P09 P09_c01.jpg scan_box=846,1073,948,1159 size=700x590
2026-12-01 10:56:18 UTC  CROP  P10 P10_c01.jpg scan_box=1017,1073,1194,1174 size=700x399
2026-12-01 10:56:18 UTC  CROP  P11 P11_c01.jpg scan_box=597,1173,1274,1258 size=700x88
2026-12-01 10:56:18 UTC  CROP  P12 P12_c01.jpg scan_box=1278,1269,1368,1328 size=700x459
2026-12-01 10:56:18 UTC  CROP  P13 P13_c01.jpg scan_box=432,1474,911,1601 size=700x186
2026-12-01 10:56:18 UTC  CROP  P13 P13_c02.jpg scan_box=921,1469,1216,1557 size=700x209
2026-12-01 10:56:18 UTC  CROP  P13 P13_c03.jpg scan_box=450,1591,931,1676 size=700x124 on=G06
2026-12-01 10:56:18 UTC  CROP  P15 P15_c01.jpg scan_box=1115,1956,1483,2059 size=700x196
2026-12-01 10:56:18 UTC  CROP  P16 P16_c01.jpg scan_box=1217,2008,1640,2154 size=700x242
2026-12-01 10:56:18 UTC  CROP  P17 P17_c01.jpg scan_box=669,2216,1227,2279 size=700x79
2026-12-01 10:56:49 UTC  CROP  P05 P05_c02.jpg scan_box=1163,599,1502,686 size=700x180
2026-12-01 10:56:49 UTC  CROP  P05 P05_c03.jpg scan_box=278,746,992,808 size=700x61
2026-12-01 10:56:49 UTC  CROP  P07 P07_c02.jpg scan_box=716,842,999,929 size=700x215
2026-12-01 10:56:49 UTC  CROP  P07 P07_c03.jpg scan_box=1036,840,1241,908 size=700x232
2026-12-01 10:56:49 UTC  CROP  P08 P08_c02.jpg scan_box=1196,903,1371,999 size=700x384
2026-12-01 10:56:49 UTC  CROP  P10 P10_c02.jpg scan_box=805,1139,1275,1259 size=700x179 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P14 P14_c01.jpg scan_box=852,1653,1311,1800 size=700x224 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P14 P14_c02.jpg scan_box=1020,1740,1188,1888 size=700x617 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P17 P17_c02.jpg scan_box=665,2194,1228,2318 size=700x154 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P18 P18_c01.jpg scan_box=7,171,359,558 size=637x700 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P19 P19_c01.jpg scan_box=143,908,713,1151 size=700x298 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P19 P19_c02.jpg scan_box=271,1059,658,1179 size=700x217 on=page.jpg
2026-12-01 10:56:49 UTC  CROP  P02 P02_c02.jpg scan_box=241,273,634,357 size=700x150
2026-12-01 10:57:35 UTC  CROP  P17 P17_c03.jpg scan_box=785,2240,835,2279 size=700x546
2026-12-01 10:57:35 UTC  CROP  P19 P19_c03.jpg scan_box=649,983,1220,1127 size=700x177 on=page.jpg
2026-12-01 10:57:35 UTC  CROP  P05 P05_c04.jpg scan_box=1082,671,1653,748 size=700x94
2026-12-01 10:57:35 UTC  CROP  P08 P08_c03.jpg scan_box=1127,911,1191,994 size=540x700
2026-12-01 10:57:35 UTC  CROP  P07 P07_c04.jpg scan_box=706,850,796,913 size=700x490
2026-12-01 10:57:38 UTC  READINGS  places=19 letters=34 seen_sha256=cc27508c14b19f3b3757eae5194991d613acbf2e0c2f70a9bb2d642eadf19635
2026-12-01 10:58:57 UTC  CROP  P03 P03_c02.jpg scan_box=1231,334,1638,466 size=700x227 on=page.jpg
2026-12-01 10:58:57 UTC  CROP  P05 P05_c05.jpg scan_box=310,752,934,802 size=700x56
2026-12-01 10:58:57 UTC  CROP  P19 P19_c04.jpg scan_box=976,979,1244,1095 size=700x303 on=page.jpg
2026-12-01 10:58:58 UTC  CROP  P08 P08_c04.jpg scan_box=1179,909,1345,995 size=700x363
2026-12-01 10:58:58 UTC  CROP  P10 P10_c03.jpg scan_box=862,1009,1199,1084 size=700x156
2026-12-01 10:59:02 UTC  APPLY  places=19 changed=3 page_sha256=a21e0ba96a517df2e406f5c0b01b9cb1d9d231771d2ecdc2d47d28cb7157464e answers_sha256=0d843ef9363d0f549faf4aa4abe29fda18e313bff0a56e22062d78040a671d0d unknown_commands=0
2026-12-01 10:59:05 UTC  DONE  all conditions hold
```
