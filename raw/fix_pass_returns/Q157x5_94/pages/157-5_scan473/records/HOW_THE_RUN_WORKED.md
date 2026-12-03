# How the run worked: Q157x5_94_157-5_473

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_94_157-5_473

Page: cote 157-5, scan 473. Written by tools/done.py from out/progress.log, 2026-12-03 16:51:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:25:14 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=12
2026-12-03 16:26:15 UTC  CROP  P01 P01_c01.jpg scan_box=524,237,705,360 size=700x476
2026-12-03 16:26:16 UTC  CROP  P01 P01_c02.jpg scan_box=1119,230,1431,327 size=700x218
2026-12-03 16:26:16 UTC  CROP  P03 P03_c01.jpg scan_box=1495,546,1624,657 size=700x602
2026-12-03 16:26:16 UTC  CROP  P04 P04_c01.jpg scan_box=475,710,622,858 size=695x700
2026-12-03 16:26:16 UTC  CROP  P06 P06_c01.jpg scan_box=1093,1105,1273,1231 size=700x490
2026-12-03 16:26:16 UTC  CROP  P07 P07_c01.jpg scan_box=404,1477,628,1585 size=700x338
2026-12-03 16:26:17 UTC  CROP  P08 P08_c01.jpg scan_box=1407,1658,1635,1755 size=700x298
2026-12-03 16:26:17 UTC  CROP  P09 P09_c01.jpg scan_box=728,1922,1022,2041 size=700x283
2026-12-03 16:26:17 UTC  CROP  P10 P10_c01.jpg scan_box=1074,1810,1414,1933 size=700x253
2026-12-03 16:26:17 UTC  CROP  P10 P10_c02.jpg scan_box=1344,1762,1643,1904 size=700x332
2026-12-03 16:26:17 UTC  CROP  P11 P11_c01.jpg scan_box=260,2196,429,2329 size=700x551
2026-12-03 16:26:17 UTC  CROP  P12 P12_c01.jpg scan_box=1270,2140,1451,2242 size=700x394
2026-12-03 16:27:55 UTC  READINGS  places=10 letters=10 seen_sha256=08d934df4ceffeda2f4753b9657541f370c0fd32cac5c8dce4460c9c40164145
2026-12-03 16:28:49 UTC  CROP  X01 X01_c01.jpg scan_box=265,2165,369,2253 size=700x592 on=G03
2026-12-03 16:30:52 UTC  APPLY  places=10 changed=10 page_sha256=90131601e476f92d621bdda07dc04af97c1ba9f403435fd34af4edc3ed7e7ff6 answers_sha256=22efc2e5619a5a6c6acd259f6d9da89f915a152a672d2eadfc9611f396fe2c56 unknown_commands=0
2026-12-03 16:30:53 UTC  DONE  all conditions hold
2026-12-03 16:51:01 UTC  DONE  all conditions hold
```
