# How the run worked: Q157x2_66_157-2_330

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_66_157-2_330

Page: cote 157-2, scan 330. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:52 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=41
2026-12-03 15:51:32 UTC  CROP  P01 P01_c01.jpg scan_box=1142,40,1426,178 size=700x340
2026-12-03 15:51:33 UTC  CROP  P02 P02_c01.jpg scan_box=859,179,972,262 size=700x514
2026-12-03 15:51:33 UTC  CROP  P03 P03_c01.jpg scan_box=1367,217,1470,320 size=700x700
2026-12-03 15:51:33 UTC  CROP  P14 P14_c01.jpg scan_box=655,1092,897,1194 size=700x295
2026-12-03 15:51:33 UTC  CROP  P15 P15_c01.jpg scan_box=643,1179,767,1249 size=700x395
2026-12-03 15:51:34 UTC  CROP  P16 P16_c01.jpg scan_box=1238,1134,1450,1228 size=700x310
2026-12-03 15:51:34 UTC  CROP  P17 P17_c01.jpg scan_box=242,1213,965,1316 size=700x100
2026-12-03 15:51:34 UTC  CROP  P21 P21_c01.jpg scan_box=252,1408,452,1480 size=700x252
2026-12-03 15:51:34 UTC  CROP  P23 P23_c01.jpg scan_box=980,1371,1078,1434 size=700x450
2026-12-03 15:51:35 UTC  CROP  P24 P24_c01.jpg scan_box=490,1440,1014,1565 size=700x167
2026-12-03 15:51:35 UTC  CROP  P27 P27_c01.jpg scan_box=1239,1534,1367,1613 size=700x432
2026-12-03 15:51:35 UTC  CROP  P30 P30_c01.jpg scan_box=262,1734,448,1813 size=700x297
2026-12-03 15:51:35 UTC  CROP  P35 P35_c01.jpg scan_box=520,1929,803,2059 size=700x322 on=G04
2026-12-03 15:51:36 UTC  CROP  P35 P35_c02.jpg scan_box=807,1879,1264,2023 size=700x221 on=G04
2026-12-03 15:51:36 UTC  CROP  P40 P40_c01.jpg scan_box=595,2194,1290,2277 size=700x84
2026-12-03 15:51:36 UTC  CROP  P41 P41_c01.jpg scan_box=954,2255,1349,2333 size=700x138
2026-12-03 15:51:37 UTC  CROP  P41 P41_c02.jpg scan_box=1487,2228,1664,2317 size=700x352
2026-12-03 15:53:06 UTC  CROP  P23 P23_c02.jpg scan_box=881,1371,984,1445 size=700x503
2026-12-03 15:53:34 UTC  READINGS  places=15 letters=15 seen_sha256=d75bebef8510a27aeedfe9abdba65308fa1068e084a7f203bb7dea5b70d08dc2
2026-12-03 15:56:50 UTC  APPLY  places=15 changed=6 page_sha256=a310cb9826782b507536422b08448d005d799aa144b7bd9fe48f530a948089e3 answers_sha256=7ba2d21153a769aec12d73f9de15d18a67dec402fd9225930f5867b4ce475f05 unknown_commands=0
2026-12-03 15:56:51 UTC  DONE  all conditions hold
2026-12-03 16:07:40 UTC  DONE  all conditions hold
```
