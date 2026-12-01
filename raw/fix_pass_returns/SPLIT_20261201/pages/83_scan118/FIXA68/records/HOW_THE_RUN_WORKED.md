# How the run worked: FIXA68_83_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_118

Page: cote 83, scan 118. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:28:06 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=14
2026-12-01 15:28:45 UTC  CROP  P04 P04_c01.jpg scan_box=678,307,848,385 size=700x321
2026-12-01 15:28:45 UTC  CROP  P05 P05_c01.jpg scan_box=1300,306,1410,449 size=538x700
2026-12-01 15:28:45 UTC  CROP  P08 P08_c01.jpg scan_box=374,656,641,767 size=700x291
2026-12-01 15:28:45 UTC  CROP  P08 P08_c02.jpg scan_box=717,658,1087,766 size=700x204
2026-12-01 15:28:45 UTC  CROP  P09 P09_c01.jpg scan_box=211,1045,435,1153 size=700x338
2026-12-01 15:28:45 UTC  CROP  P10 P10_c01.jpg scan_box=531,1030,816,1134 size=700x255
2026-12-01 15:28:45 UTC  CROP  P11 P11_c01.jpg scan_box=593,1162,958,1300 size=700x265
2026-12-01 15:28:45 UTC  CROP  P11 P11_c02.jpg scan_box=1029,1159,1228,1255 size=700x338
2026-12-01 15:28:59 UTC  CROP  P12 P12_c01.jpg scan_box=615,1374,783,1473 size=700x413
2026-12-01 15:28:59 UTC  CROP  P12 P12_c02.jpg scan_box=795,1344,1261,1444 size=700x150
2026-12-01 15:28:59 UTC  CROP  P13 P13_c01.jpg scan_box=603,1495,736,1575 size=700x421
2026-12-01 15:28:59 UTC  CROP  P14 P14_c01.jpg scan_box=1173,1445,1454,1525 size=700x199
2026-12-01 15:28:59 UTC  CROP  P16 P16_c01.jpg scan_box=692,1771,1024,1844 size=700x154
2026-12-01 15:28:59 UTC  CROP  P17 P17_c01.jpg scan_box=654,1917,943,1999 size=700x199
2026-12-01 15:29:00 UTC  CROP  P17 P17_c02.jpg scan_box=968,1868,1155,1957 size=700x333
2026-12-01 15:29:00 UTC  CROP  P19 P19_c01.jpg scan_box=262,2097,377,2148 size=700x310
2026-12-01 15:29:00 UTC  CROP  P20 P20_c01.jpg scan_box=578,2106,940,2222 size=700x224
2026-12-01 15:29:00 UTC  CROP  P20 P20_c02.jpg scan_box=939,2078,1220,2158 size=700x199
2026-12-01 15:29:00 UTC  CROP  P20 P20_c03.jpg scan_box=1223,2046,1596,2140 size=700x176
2026-12-01 15:29:00 UTC  CROP  P22 P22_c01.jpg scan_box=545,2209,874,2343 size=700x285
2026-12-01 15:29:00 UTC  CROP  P22 P22_c02.jpg scan_box=969,2186,1434,2320 size=700x202
2026-12-01 15:30:02 UTC  CROP  P08 P08_c03.jpg scan_box=534,672,653,742 size=700x412
2026-12-01 15:30:02 UTC  CROP  P09 P09_c02.jpg scan_box=343,1064,436,1117 size=700x399
2026-12-01 15:30:02 UTC  CROP  P17 P17_c03.jpg scan_box=1045,1872,1117,1933 size=700x593
2026-12-01 15:30:02 UTC  CROP  P20 P20_c04.jpg scan_box=1213,2058,1433,2133 size=700x239
2026-12-01 15:30:02 UTC  CROP  P20 P20_c05.jpg scan_box=1457,2025,1594,2137 size=700x572
2026-12-01 15:30:02 UTC  CROP  P22 P22_c03.jpg scan_box=1248,2185,1456,2307 size=700x411
2026-12-01 15:30:02 UTC  CROP  P19 P19_c02.jpg scan_box=247,2077,752,2162 size=700x118
2026-12-01 15:30:36 UTC  READINGS  places=14 letters=18 seen_sha256=5a9c2a83cea36202af5b3c541f09c11128e5e1f04b39dc3a7b3ff5f1edb10a2c
2026-12-01 15:31:17 UTC  CROP  P04 P04_c02.jpg scan_box=758,308,844,381 size=700x594
2026-12-01 15:31:17 UTC  CROP  P20 P20_c06.jpg scan_box=1413,2003,1579,2126 size=700x519 on=G05
2026-12-01 15:31:17 UTC  CROP  P08 P08_c04.jpg scan_box=723,670,840,765 size=700x568
2026-12-01 15:31:17 UTC  CROP  P09 P09_c03.jpg scan_box=336,1045,436,1132 size=700x609
2026-12-01 15:31:17 UTC  CROP  P22 P22_c04.jpg scan_box=1375,2193,1506,2267 size=700x395
2026-12-01 15:32:39 UTC  APPLY  places=14 changed=3 page_sha256=37b74b5c6f8a535709cf017f7bfa3248ca96aae56bac6f1e56ba338f12c3a139 answers_sha256=d43f55bd0f0b0f46cf391cb235b2c0f11ad3170315f25b2c6130a91294188c0e unknown_commands=0
2026-12-01 15:33:00 UTC  DONE  all conditions hold
2026-12-01 15:39:39 UTC  DONE  all conditions hold
```
