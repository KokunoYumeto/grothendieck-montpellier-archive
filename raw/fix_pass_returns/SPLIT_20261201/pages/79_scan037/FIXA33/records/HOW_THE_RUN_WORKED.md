# How the run worked: FIXA33_79_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA33_79_037

Page: cote 79, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:12:11 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=5
2026-12-01 15:12:28 UTC  CROP  P01 P01_c01.jpg scan_box=564,259,1011,342 size=700x130
2026-12-01 15:12:28 UTC  CROP  P01 P01_c02.jpg scan_box=566,338,1006,406 size=700x108
2026-12-01 15:12:28 UTC  CROP  P03 P03_c01.jpg scan_box=418,520,811,589 size=700x123
2026-12-01 15:12:28 UTC  CROP  P03 P03_c02.jpg scan_box=411,598,1042,664 size=700x73
2026-12-01 15:12:28 UTC  CROP  P03 P03_c03.jpg scan_box=430,644,652,753 size=700x344
2026-12-01 15:12:29 UTC  CROP  P03 P03_c04.jpg scan_box=1298,544,1585,667 size=700x300
2026-12-01 15:12:29 UTC  CROP  P04 P04_c01.jpg scan_box=513,888,726,969 size=700x266
2026-12-01 15:12:29 UTC  CROP  P04 P04_c02.jpg scan_box=501,992,700,1076 size=700x295
2026-12-01 15:12:29 UTC  CROP  P04 P04_c03.jpg scan_box=863,854,1172,1060 size=700x467
2026-12-01 15:12:29 UTC  CROP  P05 P05_c01.jpg scan_box=814,1125,1355,1217 size=700x119
2026-12-01 15:12:29 UTC  CROP  P05 P05_c02.jpg scan_box=821,1212,1321,1321 size=700x153
2026-12-01 15:12:29 UTC  CROP  P05 P05_c03.jpg scan_box=1317,1197,1664,1285 size=700x178
2026-12-01 15:12:29 UTC  CROP  P08 P08_c01.jpg scan_box=1029,1947,1218,2063 size=700x430
2026-12-01 15:12:49 UTC  CROP  P01 P01_c03.jpg scan_box=806,338,915,397 size=700x379
2026-12-01 15:12:49 UTC  CROP  P03 P03_c05.jpg scan_box=1421,602,1510,675 size=700x574
2026-12-01 15:12:49 UTC  CROP-REFUSED  P03 used=15 cap=15
2026-12-01 15:13:08 UTC  READINGS  places=5 letters=10 seen_sha256=8c66e3cff621f332fa7c43db6fcc6f9440b7ba88e3a8f76f699a53ef9288afb9
2026-12-01 15:14:08 UTC  APPLY  places=5 changed=3 page_sha256=20e22a672fa8b55e33e3a8777b8cbb60a247f3512ed0cd0736b595910c0a761c answers_sha256=f8bdd0d2fa2004af3419b28e87eae70f4310204255eabd1e1174ea01ec151bb5 unknown_commands=0
2026-12-01 15:14:12 UTC  DONE  all conditions hold
2026-12-01 15:38:14 UTC  DONE  all conditions hold
```
