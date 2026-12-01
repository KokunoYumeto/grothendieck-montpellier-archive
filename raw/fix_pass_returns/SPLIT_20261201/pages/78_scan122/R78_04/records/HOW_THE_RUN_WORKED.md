# How the run worked: R78_04_78_122

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_04_78_122

Page: cote 78, scan 122. Written by tools/done.py from out/progress.log, 2026-12-01 18:03:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PLAIN | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:54:02 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=8
2026-12-01 17:54:50 UTC  CROP  P01 P01_c01.jpg scan_box=655,144,803,228 size=700x397
2026-12-01 17:54:50 UTC  CROP  P02 P02_c01.jpg scan_box=455,280,665,350 size=700x233
2026-12-01 17:54:51 UTC  CROP  P03 P03_c01.jpg scan_box=400,524,746,622 size=700x198
2026-12-01 17:54:51 UTC  CROP  P04 P04_c01.jpg scan_box=257,678,775,764 size=700x116
2026-12-01 17:54:51 UTC  CROP  P05 P05_c01.jpg scan_box=172,750,426,840 size=700x248
2026-12-01 17:54:51 UTC  CROP  P06 P06_c01.jpg scan_box=679,813,1077,972 size=700x280
2026-12-01 17:54:51 UTC  CROP  P07 P07_c01.jpg scan_box=1391,1346,1664,1484 size=700x354
2026-12-01 17:54:51 UTC  CROP  P09 P09_c01.jpg scan_box=883,1958,1409,2210 size=700x335
2026-12-01 17:54:52 UTC  CROP  P14 P14_c01.jpg scan_box=47,974,256,1577 size=243x700
2026-12-01 17:54:52 UTC  CROP  P17 P17_c01.jpg scan_box=1283,1781,1522,1940 size=700x466 on=G05
2026-12-01 17:55:17 UTC  READINGS  places=10 letters=19 seen_sha256=ec3097bb0a416a95fc519c6af172546664457fa9a3a527604e9c766769f03e64
2026-12-01 17:55:51 UTC  CROP  P07 P07_c02.jpg scan_box=160,1201,612,1367 size=700x257
2026-12-01 17:55:51 UTC  CROP  P14 P14_c02.jpg scan_box=877,1964,1426,2312 size=700x444 on=G05
2026-12-01 17:55:52 UTC  CROP  P09 P09_c02.jpg scan_box=280,1625,766,1923 size=700x429
2026-12-01 17:56:24 UTC  APPLY  places=10 changed=0 page_sha256=c45c6e556ae19321c7e1bf19288936c45390916c8ef9bc104bb3846fecd6fccc answers_sha256=43991b40424afc015ec678b216ed93fb70e83e907bd2bf889d0af120fa78538a unknown_commands=0
2026-12-01 17:56:25 UTC  DONE  all conditions hold
2026-12-01 18:03:01 UTC  DONE  all conditions hold
2026-12-01 18:03:55 UTC  DONE  all conditions hold
```
