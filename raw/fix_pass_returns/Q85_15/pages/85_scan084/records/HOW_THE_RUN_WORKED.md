# How the run worked: Q85_15_85_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_15_85_084

Page: cote 85, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 08:40:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:34:03 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=32
2026-12-03 08:35:13 UTC  CROP  P02 P02_c01.jpg scan_box=539,34,658,115 size=700x476
2026-12-03 08:35:14 UTC  CROP  P03 P03_c01.jpg scan_box=779,37,888,123 size=700x552
2026-12-03 08:35:14 UTC  CROP  P04 P04_c01.jpg scan_box=901,64,997,134 size=700x510
2026-12-03 08:35:14 UTC  CROP  P05 P05_c01.jpg scan_box=412,120,706,240 size=700x286
2026-12-03 08:35:15 UTC  CROP  P05 P05_c02.jpg scan_box=892,126,978,248 size=493x700
2026-12-03 08:35:15 UTC  CROP  P06 P06_c01.jpg scan_box=545,346,853,609 size=700x598
2026-12-03 08:35:16 UTC  CROP  P07 P07_c01.jpg scan_box=960,364,1063,438 size=700x503
2026-12-03 08:35:16 UTC  CROP  P08 P08_c01.jpg scan_box=1205,342,1521,676 size=662x700
2026-12-03 08:35:16 UTC  CROP  P09 P09_c01.jpg scan_box=669,651,912,749 size=700x282
2026-12-03 08:35:17 UTC  CROP  P12 P12_c01.jpg scan_box=1197,919,1398,980 size=700x212 on=G03
2026-12-03 08:35:17 UTC  CROP  P16 P16_c01.jpg scan_box=714,1088,908,1164 size=700x274
2026-12-03 08:35:18 UTC  CROP  P16 P16_c02.jpg scan_box=915,1088,1247,1166 size=700x164
2026-12-03 08:35:18 UTC  CROP  P18 P18_c01.jpg scan_box=404,1190,540,1260 size=700x360
2026-12-03 08:35:18 UTC  CROP  P19 P19_c01.jpg scan_box=445,1247,777,1357 size=700x232
2026-12-03 08:35:19 UTC  CROP  P19 P19_c02.jpg scan_box=775,1246,1100,1349 size=700x222
2026-12-03 08:35:19 UTC  CROP  P19 P19_c03.jpg scan_box=1139,1251,1562,1349 size=700x162
2026-12-03 08:35:19 UTC  CROP  P19 P19_c04.jpg scan_box=443,1362,1084,1455 size=700x102
2026-12-03 08:35:20 UTC  CROP  P19 P19_c05.jpg scan_box=445,1457,1090,1556 size=700x107
2026-12-03 08:35:20 UTC  CROP  P19 P19_c06.jpg scan_box=1142,1359,1558,1547 size=700x316
2026-12-03 08:35:21 UTC  CROP  P20 P20_c01.jpg scan_box=1201,1598,1640,1683 size=700x136
2026-12-03 08:35:21 UTC  CROP  P21 P21_c01.jpg scan_box=424,1730,697,1794 size=700x164
2026-12-03 08:35:21 UTC  CROP  P22 P22_c01.jpg scan_box=536,1801,706,1937 size=700x560
2026-12-03 08:35:22 UTC  CROP  P22 P22_c02.jpg scan_box=694,1807,858,1940 size=700x568
2026-12-03 08:35:22 UTC  CROP  P23 P23_c01.jpg scan_box=371,1944,637,2028 size=700x221
2026-12-03 08:35:23 UTC  CROP  P27 P27_c01.jpg scan_box=612,2044,849,2138 size=700x278
2026-12-03 08:35:23 UTC  CROP  P27 P27_c02.jpg scan_box=883,2040,1076,2137 size=700x352
2026-12-03 08:35:23 UTC  CROP  P29 P29_c01.jpg scan_box=509,2183,687,2235 size=700x204
2026-12-03 08:37:18 UTC  CROP  P19 P19_c07.jpg scan_box=1393,1356,1564,1445 size=700x364
2026-12-03 08:38:00 UTC  READINGS  places=18 letters=36 seen_sha256=41c5664af8bac9e247eb09aed7c2d1ad70f2793ff4980edd956b11a318ba567a
2026-12-03 08:40:32 UTC  APPLY  places=18 changed=10 page_sha256=30129aa5013b1f0ac886dc43b848983e384e3e442859505d74efe29de10d11c3 answers_sha256=02218079aa76a043f18f679fd3e477c9919052d5bd3677d397efe34f6459425f unknown_commands=0
2026-12-03 08:40:33 UTC  DONE  all conditions hold
```
