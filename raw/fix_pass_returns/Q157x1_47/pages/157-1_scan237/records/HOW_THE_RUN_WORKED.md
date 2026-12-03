# How the run worked: Q157x1_47_157-1_237

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_47_157-1_237

Page: cote 157-1, scan 237. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:25 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=30
2026-12-03 15:47:40 UTC  CROP  P01 P01_c01.jpg scan_box=1246,88,1406,210 size=700x534
2026-12-03 15:47:40 UTC  CROP  P03 P03_c01.jpg scan_box=1411,251,1641,351 size=700x304
2026-12-03 15:47:41 UTC  CROP  P04 P04_c01.jpg scan_box=1184,343,1306,408 size=700x373
2026-12-03 15:47:41 UTC  CROP  P05 P05_c01.jpg scan_box=1146,440,1246,544 size=673x700
2026-12-03 15:47:42 UTC  CROP  P10 P10_c01.jpg scan_box=255,1191,582,1312 size=700x259
2026-12-03 15:47:42 UTC  CROP  P16 P16_c01.jpg scan_box=279,1446,774,1559 size=700x160
2026-12-03 15:47:43 UTC  CROP  P18 P18_c01.jpg scan_box=700,1452,930,1532 size=700x243
2026-12-03 15:47:43 UTC  CROP  P19 P19_c01.jpg scan_box=281,1559,447,1658 size=700x417
2026-12-03 15:47:44 UTC  CROP  P20 P20_c01.jpg scan_box=502,1534,1022,1653 size=700x160
2026-12-03 15:47:45 UTC  CROP  P21 P21_c01.jpg scan_box=410,1695,1006,1789 size=700x110
2026-12-03 15:47:45 UTC  CROP  P23 P23_c01.jpg scan_box=570,1764,857,1868 size=700x254
2026-12-03 15:47:46 UTC  CROP  P29 P29_c01.jpg scan_box=1071,2078,1645,2258 size=700x220
2026-12-03 15:47:47 UTC  CROP  P30 P30_c01.jpg scan_box=450,2249,603,2345 size=700x439
2026-12-03 15:47:47 UTC  CROP  P31 P31_c01.jpg scan_box=22,1845,382,2336 size=513x700 on=G04
2026-12-03 15:49:10 UTC  CROP  P18 P18_c02.jpg scan_box=490,1421,922,1527 size=700x172
2026-12-03 15:49:11 UTC  CROP  P21 P21_c02.jpg scan_box=905,1654,1432,1757 size=700x137
2026-12-03 15:49:11 UTC  CROP  X01 X01_c01.jpg scan_box=1403,331,1501,403 size=700x514 on=G02
2026-12-03 15:49:12 UTC  CROP  X02 X02_c01.jpg scan_box=447,1355,660,1458 size=700x338 on=G03
2026-12-03 15:50:31 UTC  READINGS  places=14 letters=14 seen_sha256=3c00ac22e51052cf67a333f65db3b6d06b9bf2473021b170166a5f502eabb006
2026-12-03 15:52:59 UTC  CROP  P28 P28_c01.jpg scan_box=796,2069,1181,2207 size=700x251
2026-12-03 15:55:47 UTC  APPLY  places=14 changed=10 page_sha256=60efef4fcb4463bad70d7c679999361d944f27c2a57ca6ac496606ec695819b6 answers_sha256=019dbb5db4bb19026609ed3e186003f2761cb60c9f096b97ef6161f9437fe48a unknown_commands=0
2026-12-03 15:55:47 UTC  DONE  all conditions hold
```
