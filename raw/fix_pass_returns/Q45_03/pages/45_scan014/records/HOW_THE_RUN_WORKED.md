# How the run worked: Q45_03_45_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_03_45_014

Page: cote 45, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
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
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: P01 (none (G01 x0.97)), P15 (none (G05 x0.95)).

## The log

```
2026-12-03 14:55:00 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=21
2026-12-03 14:56:25 UTC  CROP  P04 P04_c01.jpg scan_box=483,452,591,524 size=700x467
2026-12-03 14:56:25 UTC  CROP  P05 P05_c01.jpg scan_box=691,566,1188,643 size=700x108
2026-12-03 14:56:25 UTC  CROP  P06 P06_c01.jpg scan_box=913,797,1064,852 size=700x255
2026-12-03 14:56:25 UTC  CROP  P07 P07_c01.jpg scan_box=803,1005,899,1058 size=700x386
2026-12-03 14:56:25 UTC  CROP  P08 P08_c01.jpg scan_box=1306,959,1476,1009 size=700x206
2026-12-03 14:56:26 UTC  CROP  P09 P09_c01.jpg scan_box=821,1177,935,1236 size=700x362
2026-12-03 14:56:26 UTC  CROP  P10 P10_c01.jpg scan_box=697,1303,1095,1380 size=700x135
2026-12-03 14:56:26 UTC  CROP  P12 P12_c01.jpg scan_box=801,1630,1079,1685 size=700x138 on=G05
2026-12-03 14:56:26 UTC  CROP  P13 P13_c01.jpg scan_box=1063,1686,1338,1744 size=700x148
2026-12-03 14:56:26 UTC  CROP  P14 P14_c01.jpg scan_box=474,1786,788,1843 size=700x127
2026-12-03 14:56:27 UTC  CROP  P16 P16_c01.jpg scan_box=1503,1862,1571,1941 size=603x700
2026-12-03 14:56:27 UTC  CROP  P17 P17_c01.jpg scan_box=458,1957,635,2023 size=700x261
2026-12-03 14:56:27 UTC  CROP  P19 P19_c01.jpg scan_box=721,2035,1092,2091 size=700x106
2026-12-03 14:56:27 UTC  CROP  P20 P20_c01.jpg scan_box=1414,2016,1518,2077 size=700x411
2026-12-03 14:56:27 UTC  CROP  P21 P21_c01.jpg scan_box=471,2097,565,2167 size=700x521
2026-12-03 14:56:27 UTC  CROP  P22 P22_c01.jpg scan_box=58,2081,160,2171 size=700x618 on=page.jpg
2026-12-03 14:57:46 UTC  READINGS  places=18 letters=31 seen_sha256=20389a49b66999410f9ff7cd93e97ea890a292f665fde30980e56062594d1b35
2026-12-03 14:59:13 UTC  CROP  P04 P04_c02.jpg scan_box=615,451,709,525 size=700x551
2026-12-03 14:59:13 UTC  CROP  P08 P08_c02.jpg scan_box=1306,1039,1549,1102 size=700x181
2026-12-03 14:59:13 UTC  CROP  P10 P10_c02.jpg scan_box=1405,1295,1664,1354 size=700x159
2026-12-03 14:59:13 UTC  CROP  P14 P14_c02.jpg scan_box=478,1785,653,1840 size=700x220
2026-12-03 15:00:52 UTC  APPLY  places=18 changed=11 page_sha256=801d8e9de7baa5efe0e8a389589ee7ee54a99010524164da41a929cdea587a60 answers_sha256=deba3dc3a5ea7f1f1f04495c263695b0bfe649ca5332f0fba61276a572736d27 unknown_commands=0
2026-12-03 15:00:52 UTC  DONE  all conditions hold
```
