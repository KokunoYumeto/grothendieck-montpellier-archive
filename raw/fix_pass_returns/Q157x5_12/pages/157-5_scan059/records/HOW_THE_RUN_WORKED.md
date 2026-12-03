# How the run worked: Q157x5_12_157-5_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_12_157-5_059

Page: cote 157-5, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:47 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=27
2026-12-03 15:48:33 UTC  CROP  P02 P02_c01.jpg scan_box=1379,202,1646,323 size=700x317
2026-12-03 15:48:34 UTC  CROP  P05 P05_c01.jpg scan_box=262,423,519,538 size=700x313
2026-12-03 15:48:34 UTC  CROP  P10 P10_c01.jpg scan_box=603,1300,819,1395 size=700x308
2026-12-03 15:48:34 UTC  CROP  P11 P11_c01.jpg scan_box=1205,1239,1435,1324 size=700x259
2026-12-03 15:48:34 UTC  CROP  P15 P15_c01.jpg scan_box=1372,1562,1597,1652 size=700x280
2026-12-03 15:48:34 UTC  CROP  P16 P16_c01.jpg scan_box=1072,1672,1349,1777 size=700x265
2026-12-03 15:48:35 UTC  CROP  P17 P17_c01.jpg scan_box=665,1829,767,1907 size=700x535
2026-12-03 15:48:35 UTC  CROP  P21 P21_c01.jpg scan_box=218,2133,526,2246 size=700x257
2026-12-03 15:48:35 UTC  CROP  P22 P22_c01.jpg scan_box=562,2112,773,2226 size=700x378
2026-12-03 15:49:42 UTC  CROP  P23 P23_c01.jpg scan_box=965,2077,1159,2162 size=700x307
2026-12-03 15:49:59 UTC  READINGS  places=9 letters=9 seen_sha256=8005bdd2148a09c12ee56e6d47e8d855dc34cbccc3a6b844327f02a250aebfdb
2026-12-03 15:51:20 UTC  CROP  P06 P06_c01.jpg scan_box=629,383,1060,506 size=700x200
2026-12-03 15:51:20 UTC  CROP  P09 P09_c01.jpg scan_box=642,976,1616,1170 size=700x139
2026-12-03 15:52:47 UTC  APPLY  places=9 changed=7 page_sha256=fcc50c50c1279a0fa4163fa23f04d53a34b7164372088cf705cb0a775edc95be answers_sha256=828360d29766df81a6cba34b1f6e99b20b0a79c42b3b10668bb348c05f583789 unknown_commands=0
2026-12-03 15:52:47 UTC  DONE  all conditions hold
```
