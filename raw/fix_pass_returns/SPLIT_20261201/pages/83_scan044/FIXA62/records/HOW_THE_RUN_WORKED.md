# How the run worked: FIXA62_83_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA62_83_044

Page: cote 83, scan 44. Written by tools/done.py from out/progress.log, 2026-12-01 15:55:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:46 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=14
2026-12-01 15:11:15 UTC  CROP  P01 P01_c01.jpg scan_box=1084,79,1186,171 size=700x631
2026-12-01 15:11:16 UTC  CROP  P03 P03_c01.jpg scan_box=1123,178,1619,280 size=700x144
2026-12-01 15:11:17 UTC  CROP  P03 P03_c02.jpg scan_box=234,299,535,389 size=700x209
2026-12-01 15:11:18 UTC  CROP  P03 P03_c03.jpg scan_box=513,302,835,390 size=700x191
2026-12-01 15:11:19 UTC  CROP  P03 P03_c04.jpg scan_box=877,300,1302,387 size=700x143
2026-12-01 15:11:21 UTC  CROP  P04 P04_c01.jpg scan_box=1075,385,1221,566 size=565x700
2026-12-01 15:11:23 UTC  CROP  P04 P04_c02.jpg scan_box=1214,380,1424,566 size=700x620
2026-12-01 15:11:25 UTC  CROP  P06 P06_c01.jpg scan_box=753,700,907,816 size=700x527
2026-12-01 15:11:26 UTC  CROP  P06 P06_c02.jpg scan_box=914,717,1053,816 size=700x499
2026-12-01 15:11:27 UTC  CROP  P08 P08_c01.jpg scan_box=654,1082,873,1219 size=700x438
2026-12-01 15:11:27 UTC  CROP  P08 P08_c02.jpg scan_box=1040,1079,1286,1227 size=700x421
2026-12-01 15:11:28 UTC  CROP  P09 P09_c01.jpg scan_box=889,1229,1209,1313 size=700x184
2026-12-01 15:11:30 UTC  CROP  P12 P12_c01.jpg scan_box=539,1492,762,1642 size=700x471
2026-12-01 15:11:31 UTC  CROP  P12 P12_c02.jpg scan_box=833,1491,1017,1636 size=700x552
2026-12-01 15:11:34 UTC  CROP  P13 P13_c01.jpg scan_box=630,1674,814,1810 size=700x517
2026-12-01 15:11:36 UTC  CROP  P13 P13_c02.jpg scan_box=984,1674,1170,1812 size=700x519
2026-12-01 15:11:36 UTC  CROP  P15 P15_c01.jpg scan_box=1085,1900,1455,2010 size=700x208
2026-12-01 15:11:37 UTC  CROP  P16 P16_c01.jpg scan_box=442,2105,1004,2227 size=700x152
2026-12-01 15:11:38 UTC  CROP  P18 P18_c01.jpg scan_box=560,2275,668,2352 size=700x499
2026-12-01 15:11:39 UTC  CROP  P19 P19_c01.jpg scan_box=674,2273,1033,2351 size=700x152
2026-12-01 15:11:39 UTC  CROP  P20 P20_c01.jpg scan_box=1032,2275,1171,2333 size=700x292
2026-12-01 15:11:40 UTC  CROP  P21 P21_c01.jpg scan_box=1179,2274,1393,2340 size=700x216
2026-12-01 15:12:13 UTC  READINGS  places=14 letters=24 seen_sha256=bd34def06601e982a2353c12f47a319a398f1cd3d943fafe04ad4f89066976e3
2026-12-01 15:12:34 UTC  CROP  P18 P18_c02.jpg scan_box=247,2276,569,2351 size=700x163
2026-12-01 15:12:35 UTC  CROP  P06 P06_c03.jpg scan_box=1289,663,1425,765 size=700x525
2026-12-01 15:12:35 UTC  CROP  P04 P04_c03.jpg scan_box=1075,303,1346,470 size=700x431
2026-12-01 15:12:36 UTC  CROP  P19 P19_c02.jpg scan_box=751,2290,865,2343 size=700x325
2026-12-01 15:12:38 UTC  CROP  P12 P12_c03.jpg scan_box=683,1553,764,1660 size=530x700
2026-12-01 15:12:41 UTC  CROP  P03 P03_c05.jpg scan_box=1136,195,1217,275 size=700x691
2026-12-01 15:13:54 UTC  APPLY  places=14 changed=9 page_sha256=4cd7ac0ea6dd6fe3260cae14213afcffbd66b44ed137238efd1bf28ccda476e3 answers_sha256=694a72560c0b871dc75d8b6d75613b287c9d7b29257ec8998845b11b7fa3c753 unknown_commands=0
2026-12-01 15:13:56 UTC  DONE  all conditions hold
2026-12-01 15:14:47 UTC  APPLY  places=14 changed=9 page_sha256=f653b0b8f7967b4b055b5a63168b6db2e3cefd89038ae935164c2abc22f955c6 answers_sha256=ac5fcd809bff8916063808a40d8ee773703572074e0225e98a4505b32c1fd518 unknown_commands=0
2026-12-01 15:14:48 UTC  DONE  all conditions hold
2026-12-01 15:55:12 UTC  DONE  all conditions hold
```
