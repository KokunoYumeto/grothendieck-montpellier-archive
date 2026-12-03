# How the run worked: Q157x4_35_157-4_175

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_35_157-4_175

Page: cote 157-4, scan 175. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:27 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=23
2026-12-03 15:23:13 UTC  CROP  P01 P01_c01.jpg scan_box=818,28,894,99 size=700x654
2026-12-03 15:23:13 UTC  CROP  P02 P02_c01.jpg scan_box=622,433,1389,675 size=700x221
2026-12-03 15:23:14 UTC  CROP  P04 P04_c01.jpg scan_box=1222,852,1648,942 size=700x148 on=G03
2026-12-03 15:23:14 UTC  CROP  P05 P05_c01.jpg scan_box=355,1056,494,1149 size=700x468
2026-12-03 15:23:14 UTC  CROP  P09 P09_c01.jpg scan_box=946,1279,1090,1364 size=700x413
2026-12-03 15:23:15 UTC  CROP  P13 P13_c01.jpg scan_box=1126,1269,1223,1352 size=700x599
2026-12-03 15:23:15 UTC  CROP  P13 P13_c02.jpg scan_box=1352,1647,1481,1751 size=700x564
2026-12-03 15:23:15 UTC  CROP  P14 P14_c01.jpg scan_box=766,1903,956,2003 size=700x368
2026-12-03 15:23:15 UTC  CROP  P15 P15_c01.jpg scan_box=1190,1861,1354,1936 size=700x320 on=G04
2026-12-03 15:23:16 UTC  CROP  P16 P16_c01.jpg scan_box=307,2004,412,2098 size=700x627 on=G04
2026-12-03 15:23:16 UTC  CROP  P17 P17_c01.jpg scan_box=1058,1937,1237,2028 size=700x356 on=G04
2026-12-03 15:23:16 UTC  CROP  P18 P18_c01.jpg scan_box=1253,1926,1364,2003 size=700x486
2026-12-03 15:23:17 UTC  CROP  P19 P19_c01.jpg scan_box=1367,1914,1587,1989 size=700x239
2026-12-03 15:23:17 UTC  CROP  P21 P21_c01.jpg scan_box=314,2273,565,2340 size=700x187
2026-12-03 15:23:17 UTC  CROP  X01 X01_c01.jpg scan_box=1278,2184,1579,2269 size=700x198 on=G04
2026-12-03 15:24:43 UTC  READINGS  places=13 letters=13 seen_sha256=7bdcb9239d49fc97d04272fa7d552fd396934e9b4925c153b01df2f9c922068b
2026-12-03 15:28:55 UTC  CROP  X02 X02_c01.jpg scan_box=881,1812,1234,1892 size=700x159 on=G04
2026-12-03 15:30:57 UTC  APPLY  places=13 changed=12 page_sha256=ebdfa5870c26c88825806ce7525f5229c96801c5d50ac047cb2b75198bde2a64 answers_sha256=ed99d598b21faca3e4bcebc0c7d8568e6d395dd79ac81ee3a3bfba8dfa0cdf5f unknown_commands=0
2026-12-03 15:30:58 UTC  DONE  all conditions hold
```
