# How the run worked: FIXA98_78_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA98_78_085

Page: cote 78, scan 85. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:34 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 15:10:00 UTC  CROP  P02 P02_c01.jpg scan_box=1357,25,1684,145 size=700x257
2026-12-01 15:10:02 UTC  CROP  P03 P03_c01.jpg scan_box=358,162,725,263 size=700x193
2026-12-01 15:10:04 UTC  CROP  P03 P03_c02.jpg scan_box=780,133,1244,293 size=700x241
2026-12-01 15:10:06 UTC  CROP  P03 P03_c03.jpg scan_box=1411,174,1636,253 size=700x246
2026-12-01 15:10:07 UTC  CROP  P03 P03_c04.jpg scan_box=266,287,508,381 size=700x272
2026-12-01 15:10:08 UTC  CROP  P03 P03_c05.jpg scan_box=311,342,427,415 size=700x441
2026-12-01 15:10:10 UTC  CROP  P03 P03_c06.jpg scan_box=982,332,1096,398 size=700x405
2026-12-01 15:10:11 UTC  CROP  P03 P03_c07.jpg scan_box=985,422,1220,509 size=700x259
2026-12-01 15:10:13 UTC  CROP  P04 P04_c01.jpg scan_box=277,676,449,764 size=700x358
2026-12-01 15:10:17 UTC  CROP  P05 P05_c01.jpg scan_box=560,766,743,834 size=700x260
2026-12-01 15:10:19 UTC  CROP  P05 P05_c02.jpg scan_box=767,750,1148,854 size=700x191
2026-12-01 15:10:22 UTC  CROP  P06 P06_c01.jpg scan_box=933,860,1131,933 size=700x258
2026-12-01 15:10:24 UTC  CROP  P07 P07_c01.jpg scan_box=1260,864,1354,931 size=700x499
2026-12-01 15:10:26 UTC  CROP  P10 P10_c01.jpg scan_box=1050,1340,1199,1414 size=700x348
2026-12-01 15:10:26 UTC  CROP  P11 P11_c01.jpg scan_box=534,1482,799,1577 size=700x251
2026-12-01 15:10:27 UTC  CROP  P11 P11_c02.jpg scan_box=800,1487,1384,1577 size=700x108
2026-12-01 15:10:28 UTC  CROP  P11 P11_c03.jpg scan_box=791,1582,1092,1671 size=700x207
2026-12-01 15:10:31 UTC  CROP  P11 P11_c04.jpg scan_box=301,1542,414,1622 size=700x496
2026-12-01 15:10:33 UTC  CROP  P14 P14_c01.jpg scan_box=1264,2104,1655,2223 size=700x213
2026-12-01 15:10:35 UTC  CROP  P16 P16_c01.jpg scan_box=1493,2204,1667,2292 size=700x354
2026-12-01 15:11:13 UTC  READINGS  places=10 letters=17 seen_sha256=b8d2349f9d96bcd338b660c24fcda218c22ba9f06634c996a57b222dcb99ceaa
2026-12-01 15:11:33 UTC  CROP  P10 P10_c02.jpg scan_box=662,1125,874,1261 size=700x449 on=page.jpg
2026-12-01 15:11:35 UTC  CROP  P10 P10_c03.jpg scan_box=1075,1346,1184,1392 size=700x295
2026-12-01 15:11:36 UTC  CROP  P05 P05_c03.jpg scan_box=764,760,828,852 size=487x700
2026-12-01 15:12:34 UTC  APPLY  places=10 changed=2 page_sha256=31de98ed5c1d0a67c8843020948f2d748f1db431ad7800acb1b2d86631c60250 answers_sha256=b79041edb7eb95c93d6a26aedb897b26bd38140c145c0cfcb127bc0836eb8d4e unknown_commands=0
2026-12-01 15:12:34 UTC  DONE  all conditions hold
2026-12-01 15:38:50 UTC  DONE  all conditions hold
```
