# How the run worked: FIXA62_83_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA62_83_048

Page: cote 83, scan 48. Written by tools/done.py from out/progress.log, 2026-12-01 15:55:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:20:29 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=19
2026-12-01 15:21:00 UTC  CROP  P02 P02_c01.jpg scan_box=1380,102,1476,158 size=700x408
2026-12-01 15:21:02 UTC  CROP  P03 P03_c01.jpg scan_box=1316,15,1671,100 size=700x168 on=page.jpg
2026-12-01 15:21:03 UTC  CROP  P04 P04_c01.jpg scan_box=423,165,542,226 size=700x359
2026-12-01 15:21:04 UTC  CROP  P05 P05_c01.jpg scan_box=475,169,633,227 size=700x257
2026-12-01 15:21:05 UTC  CROP  P08 P08_c01.jpg scan_box=375,311,599,401 size=700x281
2026-12-01 15:21:06 UTC  CROP  P08 P08_c02.jpg scan_box=575,311,725,416 size=700x490
2026-12-01 15:21:08 UTC  CROP  P08 P08_c03.jpg scan_box=714,311,865,414 size=700x477
2026-12-01 15:21:10 UTC  CROP  P10 P10_c01.jpg scan_box=555,522,885,601 size=700x168
2026-12-01 15:21:12 UTC  CROP  P10 P10_c02.jpg scan_box=1089,516,1192,572 size=700x381
2026-12-01 15:21:14 UTC  CROP  P11 P11_c01.jpg scan_box=607,785,861,882 size=700x267
2026-12-01 15:21:15 UTC  CROP  P11 P11_c02.jpg scan_box=805,798,1059,940 size=700x391
2026-12-01 15:21:16 UTC  CROP  P11 P11_c03.jpg scan_box=841,933,1206,1096 size=700x313
2026-12-01 15:21:16 UTC  CROP  P12 P12_c01.jpg scan_box=559,1011,794,1101 size=700x268
2026-12-01 15:21:17 UTC  CROP  P14 P14_c01.jpg scan_box=628,1105,928,1192 size=700x203
2026-12-01 15:21:17 UTC  CROP  P15 P15_c01.jpg scan_box=175,1206,259,1282 size=700x633
2026-12-01 15:21:18 UTC  CROP  P17 P17_c01.jpg scan_box=186,1395,279,1461 size=700x497
2026-12-01 15:21:20 UTC  CROP  P18 P18_c01.jpg scan_box=184,1472,273,1553 size=700x637
2026-12-01 15:21:22 UTC  CROP  P20 P20_c01.jpg scan_box=1495,1563,1607,1645 size=700x512
2026-12-01 15:21:23 UTC  CROP  P21 P21_c01.jpg scan_box=488,1641,584,1719 size=700x569
2026-12-01 15:21:24 UTC  CROP  P22 P22_c01.jpg scan_box=921,1593,1215,1689 size=700x229
2026-12-01 15:21:25 UTC  CROP  P24 P24_c01.jpg scan_box=1173,1801,1235,1872 size=611x700
2026-12-01 15:21:26 UTC  CROP  P26 P26_c01.jpg scan_box=584,2055,713,2155 size=700x543
2026-12-01 15:21:27 UTC  CROP  P29 P29_c01.jpg scan_box=536,2160,945,2236 size=700x130
2026-12-01 15:21:28 UTC  CROP  P30 P30_c01.jpg scan_box=1189,2234,1623,2334 size=700x161
2026-12-01 15:21:28 UTC  CROP  P32 P32_c01.jpg scan_box=681,1183,1663,1379 size=700x140 on=page.jpg
2026-12-01 15:21:29 UTC  CROP  P32 P32_c02.jpg scan_box=15,19,179,144 size=700x534 on=page.jpg
2026-12-01 15:21:56 UTC  READINGS  places=20 letters=36 seen_sha256=f2ef7be243da22f9c06cd3c585a027d341e3a21ca0790f86c05ac5db36b31414
2026-12-01 15:22:10 UTC  CROP  P32 P32_c03.jpg scan_box=656,1195,1069,1297 size=700x173 on=G04
2026-12-01 15:22:11 UTC  CROP  P32 P32_c04.jpg scan_box=992,1187,1603,1292 size=700x120 on=G04
2026-12-01 15:22:12 UTC  CROP  P32 P32_c05.jpg scan_box=715,1280,882,1329 size=700x205 on=G04
2026-12-01 15:22:12 UTC  CROP  P11 P11_c04.jpg scan_box=847,1027,1137,1094 size=700x162
2026-12-01 15:22:13 UTC  CROP  P08 P08_c04.jpg scan_box=781,360,851,413 size=700x530
2026-12-01 15:22:14 UTC  CROP  P22 P22_c02.jpg scan_box=934,1604,1190,1674 size=700x191
2026-12-01 15:23:18 UTC  APPLY  places=20 changed=8 page_sha256=c0d5648e88e3807501001ed90ed46cf6f7ad960884aa997e85eeded808d38fac answers_sha256=dee1aa810ba03c5f728f0080e2daa6ce64c35cfed65cdde8c4a116fa5c52e711 unknown_commands=0
2026-12-01 15:23:18 UTC  DONE  all conditions hold
2026-12-01 15:55:12 UTC  DONE  all conditions hold
```
