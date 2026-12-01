# How the run worked: FIXA79_77_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA79_77_051

Page: cote 77, scan 51. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:22:40 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=25
2026-12-01 15:22:59 UTC  CROP  P01 P01_c01.jpg scan_box=341,60,696,145 size=700x168
2026-12-01 15:22:59 UTC  CROP  P02 P02_c01.jpg scan_box=877,62,1067,153 size=700x335
2026-12-01 15:22:59 UTC  CROP  P03 P03_c01.jpg scan_box=777,164,1080,267 size=700x238
2026-12-01 15:22:59 UTC  CROP  P04 P04_c01.jpg scan_box=672,260,966,360 size=700x238
2026-12-01 15:23:00 UTC  CROP  P05 P05_c01.jpg scan_box=952,385,1059,454 size=700x451
2026-12-01 15:23:00 UTC  CROP  P06 P06_c01.jpg scan_box=276,483,547,577 size=700x243
2026-12-01 15:23:00 UTC  CROP  P07 P07_c01.jpg scan_box=1559,437,1670,535 size=700x618
2026-12-01 15:23:00 UTC  CROP  P08 P08_c01.jpg scan_box=530,596,608,679 size=658x700
2026-12-01 15:23:00 UTC  CROP  P09 P09_c01.jpg scan_box=632,538,993,655 size=700x227
2026-12-01 15:23:00 UTC  CROP  P10 P10_c01.jpg scan_box=662,654,939,754 size=700x253
2026-12-01 15:23:00 UTC  CROP  P12 P12_c01.jpg scan_box=588,873,678,965 size=685x700
2026-12-01 15:23:00 UTC  CROP  P13 P13_c01.jpg scan_box=629,979,1134,1077 size=700x136
2026-12-01 15:23:00 UTC  CROP  P16 P16_c01.jpg scan_box=605,1377,844,1468 size=700x267
2026-12-01 15:23:00 UTC  CROP  P17 P17_c01.jpg scan_box=1024,1470,1166,1573 size=700x508
2026-12-01 15:23:00 UTC  CROP  P17 P17_c02.jpg scan_box=1324,1470,1457,1541 size=700x374
2026-12-01 15:23:00 UTC  CROP  P18 P18_c01.jpg scan_box=690,1591,1007,1688 size=700x214
2026-12-01 15:23:00 UTC  CROP  P19 P19_c01.jpg scan_box=457,1705,756,1809 size=700x243
2026-12-01 15:23:00 UTC  CROP  P19 P19_c02.jpg scan_box=770,1710,1053,1795 size=700x210
2026-12-01 15:23:00 UTC  CROP  P20 P20_c01.jpg scan_box=736,1827,898,1912 size=700x367
2026-12-01 15:23:00 UTC  CROP  P21 P21_c01.jpg scan_box=222,1959,526,2066 size=700x246
2026-12-01 15:23:00 UTC  CROP  P23 P23_c01.jpg scan_box=1349,1877,1459,1981 size=700x662
2026-12-01 15:23:01 UTC  CROP  P24 P24_c01.jpg scan_box=366,2071,576,2159 size=700x293
2026-12-01 15:23:01 UTC  CROP  P25 P25_c01.jpg scan_box=1321,2001,1495,2093 size=700x370
2026-12-01 15:23:01 UTC  CROP  P26 P26_c01.jpg scan_box=560,2080,1130,2214 size=700x165
2026-12-01 15:23:01 UTC  CROP  P27 P27_c01.jpg scan_box=1174,2151,1527,2230 size=700x157
2026-12-01 15:23:01 UTC  CROP  P28 P28_c01.jpg scan_box=647,2228,997,2327 size=700x198
2026-12-01 15:23:20 UTC  CROP  P05 P05_c02.jpg scan_box=967,395,1037,441 size=700x460
2026-12-01 15:23:20 UTC  CROP  P11 P11_c01.jpg scan_box=1377,748,1682,847 size=700x227
2026-12-01 15:23:20 UTC  CROP  P21 P21_c02.jpg scan_box=267,1964,322,2027 size=611x700
2026-12-01 15:23:20 UTC  CROP  P23 P23_c02.jpg scan_box=1384,1891,1450,1973 size=563x700
2026-12-01 15:23:20 UTC  CROP  P27 P27_c02.jpg scan_box=247,2242,406,2306 size=700x282
2026-12-01 15:26:15 UTC  READINGS  places=25 letters=46 seen_sha256=3ffeb4192950f968ce74501d29c29177167818ef5f2fdff0606adec92f7d2973
2026-12-01 15:27:44 UTC  APPLY  places=25 changed=12 page_sha256=dd91ca7bfc9276cffd418aa39c728f0e10200e23d1fef1f2a9c500fd75547e4b answers_sha256=cd6d6a35f9c5cf089e69effb1374ad660c9d10093a358c21bb98e5c3f2655f1b unknown_commands=0
2026-12-01 15:27:55 UTC  DONE  all conditions hold
2026-12-01 15:43:09 UTC  DONE  all conditions hold
```
