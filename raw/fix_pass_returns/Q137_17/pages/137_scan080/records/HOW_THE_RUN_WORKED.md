# How the run worked: Q137_17_137_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_17_137_080

Page: cote 137, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 12:04:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: P13 (none (G02 x0.94)).

## The log

```
2026-12-03 11:47:31 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=27
2026-12-03 11:49:02 UTC  CROP  P04 P04_c01.jpg scan_box=886,249,1285,317 size=700x119
2026-12-03 11:49:02 UTC  CROP  P05 P05_c01.jpg scan_box=494,319,561,377 size=700x606
2026-12-03 11:49:02 UTC  CROP  P06 P06_c01.jpg scan_box=485,380,563,462 size=666x700
2026-12-03 11:49:02 UTC  CROP  P06 P06_c02.jpg scan_box=931,374,1100,458 size=700x348
2026-12-03 11:49:02 UTC  CROP  P06 P06_c03.jpg scan_box=1107,371,1473,455 size=700x161
2026-12-03 11:49:02 UTC  CROP  P07 P07_c01.jpg scan_box=791,484,1085,549 size=700x155 on=G01
2026-12-03 11:49:03 UTC  CROP  P08 P08_c01.jpg scan_box=476,553,535,600 size=700x558
2026-12-03 11:49:03 UTC  CROP  P09 P09_c01.jpg scan_box=551,601,746,675 size=700x266
2026-12-03 11:49:03 UTC  CROP  P09 P09_c02.jpg scan_box=986,595,1216,675 size=700x243
2026-12-03 11:49:03 UTC  CROP  P10 P10_c01.jpg scan_box=884,685,1152,767 size=700x214
2026-12-03 11:49:03 UTC  CROP  P11 P11_c01.jpg scan_box=595,778,730,835 size=700x296
2026-12-03 11:49:03 UTC  CROP  P12 P12_c01.jpg scan_box=479,841,796,923 size=700x181
2026-12-03 11:49:04 UTC  CROP  P12 P12_c02.jpg scan_box=785,845,989,982 size=700x470
2026-12-03 11:49:04 UTC  CROP  P12 P12_c03.jpg scan_box=995,843,1457,1022 size=700x271
2026-12-03 11:49:04 UTC  CROP  P14 P14_c01.jpg scan_box=863,986,1129,1066 size=700x211
2026-12-03 11:49:04 UTC  CROP  P15 P15_c01.jpg scan_box=569,1080,767,1134 size=700x191
2026-12-03 11:49:04 UTC  CROP  P16 P16_c01.jpg scan_box=783,1082,892,1128 size=700x295
2026-12-03 11:49:04 UTC  CROP  P18 P18_c01.jpg scan_box=399,1162,487,1213 size=700x406
2026-12-03 11:49:05 UTC  CROP  P19 P19_c01.jpg scan_box=961,1244,1114,1310 size=700x302
2026-12-03 11:49:05 UTC  CROP  P21 P21_c01.jpg scan_box=509,1390,747,1452 size=700x182
2026-12-03 11:49:05 UTC  CROP  P22 P22_c01.jpg scan_box=1010,1468,1510,1551 size=700x116
2026-12-03 11:49:05 UTC  CROP  P23 P23_c01.jpg scan_box=404,1569,557,1623 size=700x247
2026-12-03 11:49:05 UTC  CROP  P24 P24_c01.jpg scan_box=1011,1561,1322,1630 size=700x155
2026-12-03 11:49:05 UTC  CROP  P25 P25_c01.jpg scan_box=773,1709,1248,1794 size=700x125
2026-12-03 11:49:05 UTC  CROP  P27 P27_c01.jpg scan_box=1029,1785,1364,1844 size=700x123
2026-12-03 11:49:06 UTC  CROP  P28 P28_c01.jpg scan_box=95,1671,304,1920 size=588x700 on=G05
2026-12-03 11:49:21 UTC  CROP  P29 P29_c01.jpg scan_box=59,2112,203,2231 size=700x578 on=page.jpg
2026-12-03 11:51:40 UTC  READINGS  places=24 letters=43 seen_sha256=e28a530635864a4872531d6c556ca2b898fa810b9f8dc6051d48b9618ed0cc8a
2026-12-03 11:53:40 UTC  CROP  P14 P14_c02.jpg scan_box=863,986,1456,1066 size=700x94
2026-12-03 11:53:40 UTC  CROP  P25 P25_c02.jpg scan_box=695,1704,1007,1799 size=700x213
2026-12-03 11:53:40 UTC  CROP  P22 P22_c02.jpg scan_box=1010,1412,1281,1502 size=700x232
2026-12-03 12:01:40 UTC  CROP  X02 X02_c01.jpg scan_box=1092,1248,1249,1306 size=700x259 on=G04
2026-12-03 12:04:42 UTC  APPLY  places=24 changed=19 page_sha256=fed6bf05286b7385dfb3da3af05de7a0980885f82029e4e91b41aa28551e35c6 answers_sha256=e31d5e49c360f54f15e51fbe49ae5f14bf2b31da28d1071adfa8f387ef2c2fb3 unknown_commands=0
2026-12-03 12:04:42 UTC  DONE  all conditions hold
```
