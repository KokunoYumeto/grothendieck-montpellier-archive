# How the run worked: Q156x7_16_156-7_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_16_156-7_088

Page: cote 156-7, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 15:36:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: P10 (none (G03 x0.79)).

## The log

```
2026-12-03 15:14:58 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=20
2026-12-03 15:16:04 UTC  CROP  P02 P02_c01.jpg scan_box=279,178,529,257 size=700x221
2026-12-03 15:16:04 UTC  CROP  P03 P03_c01.jpg scan_box=266,268,552,361 size=700x228
2026-12-03 15:16:05 UTC  CROP  P04 P04_c01.jpg scan_box=534,265,654,343 size=700x455
2026-12-03 15:16:05 UTC  CROP  P05 P05_c01.jpg scan_box=851,259,1211,351 size=700x179
2026-12-03 15:16:05 UTC  CROP  P06 P06_c01.jpg scan_box=1377,194,1540,351 size=700x674
2026-12-03 15:16:05 UTC  CROP  P07 P07_c01.jpg scan_box=465,465,719,550 size=700x234
2026-12-03 15:16:05 UTC  CROP  P07 P07_c02.jpg scan_box=463,536,776,617 size=700x181
2026-12-03 15:16:06 UTC  CROP  P07 P07_c03.jpg scan_box=498,617,765,739 size=700x320
2026-12-03 15:16:06 UTC  CROP  P12 P12_c01.jpg scan_box=283,1194,434,1276 size=700x380
2026-12-03 15:16:06 UTC  CROP  P13 P13_c01.jpg scan_box=822,1146,1175,1271 size=700x248
2026-12-03 15:16:06 UTC  CROP  P15 P15_c01.jpg scan_box=696,1344,881,1425 size=700x306
2026-12-03 15:16:07 UTC  CROP  P16 P16_c01.jpg scan_box=617,1491,954,1583 size=700x191
2026-12-03 15:16:07 UTC  CROP  P17 P17_c01.jpg scan_box=1009,1556,1368,1648 size=700x179
2026-12-03 15:16:07 UTC  CROP  P19 P19_c01.jpg scan_box=557,1777,761,1864 size=700x299
2026-12-03 15:16:07 UTC  CROP  P20 P20_c01.jpg scan_box=913,1737,1010,1840 size=659x700
2026-12-03 15:16:07 UTC  CROP  P21 P21_c01.jpg scan_box=1111,1277,1648,1474 size=700x257 on=G03
2026-12-03 15:17:12 UTC  CROP  P07 P07_c04.jpg scan_box=1273,490,1612,599 size=700x225
2026-12-03 15:17:13 UTC  CROP  P20 P20_c02.jpg scan_box=1064,1717,1597,1843 size=700x165
2026-12-03 15:17:13 UTC  CROP  P09 P09_c01.jpg scan_box=590,909,966,1004 size=700x177
2026-12-03 15:17:13 UTC  CROP  P18 P18_c01.jpg scan_box=957,1658,1125,1758 size=700x417
2026-12-03 15:17:52 UTC  READINGS  places=19 letters=36 seen_sha256=adc1312ba0ef33a710d1d139cf7a6fc52cad8a16d44e7409bfe9de1ad8bed6be
2026-12-03 15:20:20 UTC  APPLY  places=19 changed=9 page_sha256=8a0e31feec1c878f77c28e3abbc2e3b00da8e98ffbeb5abcc2cd4a17763ffc64 answers_sha256=23c31f26a38a80a374370ac802ab99e513a8d04bbf95f75adacd92f1c8627079 unknown_commands=0
2026-12-03 15:20:20 UTC  DONE  all conditions hold
2026-12-03 15:36:51 UTC  DONE  all conditions hold
```
