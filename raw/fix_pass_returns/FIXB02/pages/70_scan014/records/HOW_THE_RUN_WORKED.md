# How the run worked: FIXB02_70_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_014

Page: cote 70, scan 14. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:02:18 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=0
2026-12-01 11:05:59 UTC  CROP  P01 P01_c01.jpg scan_box=393,165,579,248 size=700x312 on=G02
2026-12-01 11:06:00 UTC  CROP  P01 P01_c02.jpg scan_box=973,167,1133,241 size=700x324 on=G02
2026-12-01 11:06:00 UTC  CROP  P02 P02_c01.jpg scan_box=673,454,872,526 size=700x253 on=G03
2026-12-01 11:06:00 UTC  CROP  P02 P02_c02.jpg scan_box=164,439,324,498 size=700x258 on=G03
2026-12-01 11:06:00 UTC  CROP  P03 P03_c01.jpg scan_box=422,643,820,728 size=700x149 on=G03
2026-12-01 11:06:00 UTC  CROP  P04 P04_c01.jpg scan_box=143,803,755,923 size=700x137 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P04 P04_c02.jpg scan_box=730,799,1082,991 size=700x382 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P05 P05_c01.jpg scan_box=153,1116,389,1182 size=700x196 on=G04
2026-12-01 11:06:00 UTC  CROP  P05 P05_c02.jpg scan_box=1281,927,1665,1131 size=700x372 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P06 P06_c01.jpg scan_box=139,1310,325,1392 size=700x309 on=G05
2026-12-01 11:06:00 UTC  CROP  P07 P07_c01.jpg scan_box=696,1313,795,1376 size=700x445 on=G05
2026-12-01 11:06:00 UTC  CROP  P08 P08_c01.jpg scan_box=513,1484,585,1555 size=700x690
2026-12-01 11:06:00 UTC  CROP  P09 P09_c01.jpg scan_box=1122,1434,1606,1609 size=700x253
2026-12-01 11:06:00 UTC  CROP  P10 P10_c01.jpg scan_box=166,1620,604,1663 size=700x69
2026-12-01 11:06:00 UTC  CROP  P11 P11_c01.jpg scan_box=487,1666,619,1735 size=700x366 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P12 P12_c01.jpg scan_box=962,1706,1350,1818 size=700x202 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P12 P12_c02.jpg scan_box=986,1882,1314,2058 size=700x376 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P13 P13_c01.jpg scan_box=670,2022,958,2106 size=700x204 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P14 P14_c01.jpg scan_box=159,2118,731,2238 size=700x147 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P14 P14_c02.jpg scan_box=706,2122,1246,2270 size=700x192 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P14 P14_c03.jpg scan_box=1197,2170,1633,2286 size=700x186 on=page.jpg
2026-12-01 11:06:00 UTC  CROP  P15 P15_c01.jpg scan_box=1325,911,1645,1035 size=700x271
2026-12-01 11:06:37 UTC  CROP  P01 P01_c03.jpg scan_box=671,158,907,237 size=700x234 on=G02
2026-12-01 11:06:37 UTC  CROP  P02 P02_c03.jpg scan_box=1146,417,1609,548 size=700x198 on=G03
2026-12-01 11:06:37 UTC  CROP  P04 P04_c03.jpg scan_box=523,811,803,951 size=700x350 on=page.jpg
2026-12-01 11:06:37 UTC  CROP  P05 P05_c03.jpg scan_box=612,1027,905,1105 size=700x186 on=G04
2026-12-01 11:06:37 UTC  CROP  P05 P05_c04.jpg scan_box=507,1007,926,1127 size=700x200 on=page.jpg
2026-12-01 11:06:37 UTC  CROP  P05 P05_c05.jpg scan_box=615,1182,840,1255 size=700x227 on=G04
2026-12-01 11:06:37 UTC  CROP  P10 P10_c02.jpg scan_box=455,1586,1142,1695 size=700x111 on=page.jpg
2026-12-01 11:06:37 UTC  CROP  P12 P12_c03.jpg scan_box=471,1706,1006,2026 size=700x419 on=page.jpg
2026-12-01 11:06:37 UTC  CROP  P14 P14_c04.jpg scan_box=566,2118,954,2218 size=700x180 on=page.jpg
2026-12-01 11:06:37 UTC  CROP  P14 P14_c05.jpg scan_box=562,2210,795,2290 size=700x240 on=page.jpg
2026-12-01 11:07:50 UTC  READINGS  places=15 letters=27 seen_sha256=7acf4f97e3e5adb62ac6fe8e5ac770dd5d265a22d6e8ea74df8655ca58f6dbeb
2026-12-01 11:08:24 UTC  CROP  P09 P09_c02.jpg scan_box=1273,1402,1621,1543 size=700x284 on=page.jpg
2026-12-01 11:08:24 UTC  CROP  P10 P10_c03.jpg scan_box=694,1598,930,1679 size=700x240 on=page.jpg
2026-12-01 11:08:24 UTC  CROP  P12 P12_c04.jpg scan_box=1229,1962,1338,2034 size=700x462 on=page.jpg
2026-12-01 11:08:24 UTC  CROP  P14 P14_c06.jpg scan_box=586,2138,675,2214 size=700x598 on=page.jpg
2026-12-01 11:09:29 UTC  APPLY  places=15 changed=7 page_sha256=1adc51a00d3a6d435639d29a5e3d4d2c6032f280dd8a3742c0ea132ee731ffd2 answers_sha256=f2cc2b3bcf8a5150f6757f7cccfd2c47b691ff82b7664385555edd86b3e9bec5 unknown_commands=0
2026-12-01 11:09:30 UTC  DONE  all conditions hold
2026-12-01 15:38:30 UTC  DONE  all conditions hold
```
