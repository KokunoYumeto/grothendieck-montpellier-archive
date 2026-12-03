# How the run worked: Q157x5_67_157-5_336

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_67_157-5_336

Page: cote 157-5, scan 336. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:10:24 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=21
2026-12-03 16:11:27 UTC  CROP  P01 P01_c01.jpg scan_box=1418,112,1624,200 size=700x299
2026-12-03 16:11:27 UTC  CROP  P02 P02_c01.jpg scan_box=1346,203,1414,286 size=573x700
2026-12-03 16:11:27 UTC  CROP  P03 P03_c01.jpg scan_box=1520,302,1657,384 size=700x419
2026-12-03 16:11:27 UTC  CROP  P04 P04_c01.jpg scan_box=1249,417,1661,502 size=700x144
2026-12-03 16:11:28 UTC  CROP  P05 P05_c01.jpg scan_box=497,560,757,646 size=700x232
2026-12-03 16:11:28 UTC  CROP  P06 P06_c01.jpg scan_box=233,689,699,795 size=700x159
2026-12-03 16:11:28 UTC  CROP  P08 P08_c01.jpg scan_box=716,802,927,947 size=700x481 on=G02
2026-12-03 16:11:28 UTC  CROP  P09 P09_c01.jpg scan_box=1161,882,1615,983 size=700x156
2026-12-03 16:11:29 UTC  CROP  P10 P10_c01.jpg scan_box=1600,852,1679,972 size=461x700
2026-12-03 16:11:29 UTC  CROP  P13 P13_c01.jpg scan_box=671,1609,828,1750 size=700x629
2026-12-03 16:11:29 UTC  CROP  P18 P18_c01.jpg scan_box=1317,1948,1429,2055 size=700x669
2026-12-03 16:11:29 UTC  CROP  P18 P18_c02.jpg scan_box=1498,1959,1654,2057 size=700x440
2026-12-03 16:11:30 UTC  CROP  P21 P21_c01.jpg scan_box=1092,2162,1652,2286 size=700x155
2026-12-03 16:11:30 UTC  CROP  X01 X01_c01.jpg scan_box=1357,647,1612,740 size=700x255 on=G02
2026-12-03 16:13:29 UTC  READINGS  places=12 letters=12 seen_sha256=fc176fd21afbfb310828747bb54a7dece0e7257f9e0f8b6bd1722d210d350b34
2026-12-03 16:14:58 UTC  CROP  P08 P08_c02.jpg scan_box=603,813,704,902 size=700x617
2026-12-03 16:14:58 UTC  CROP  P13 P13_c02.jpg scan_box=1135,1565,1448,1666 size=700x226
2026-12-03 16:16:53 UTC  APPLY  places=12 changed=11 page_sha256=cfdacf11283f188f7d5f658f2296c284ced036613b3bb94f68b7266491e42032 answers_sha256=5b033b1cc425871b5786a8c2b8b14c29a3a0595734634dcfbc39593dad1ab15e unknown_commands=0
2026-12-03 16:16:53 UTC  DONE  all conditions hold
2026-12-03 16:31:08 UTC  DONE  all conditions hold
```
