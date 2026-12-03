# How the run worked: Q157x2_63_157-2_314

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_63_157-2_314

Page: cote 157-2, scan 314. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 6 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:45 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=24
2026-12-03 15:36:50 UTC  CROP  P02 P02_c01.jpg scan_box=1188,110,1386,188 size=700x276
2026-12-03 15:36:51 UTC  CROP  P04 P04_c01.jpg scan_box=843,198,1356,284 size=700x117
2026-12-03 15:36:51 UTC  CROP  P05 P05_c01.jpg scan_box=501,338,653,444 size=700x488
2026-12-03 15:36:52 UTC  CROP  P05 P05_c02.jpg scan_box=795,361,1134,440 size=700x163
2026-12-03 15:36:52 UTC  CROP  P11 P11_c01.jpg scan_box=901,729,1323,814 size=700x141
2026-12-03 15:36:53 UTC  CROP  P13 P13_c01.jpg scan_box=650,825,840,904 size=700x291
2026-12-03 15:36:53 UTC  CROP  P14 P14_c01.jpg scan_box=1476,903,1591,993 size=700x548
2026-12-03 15:36:54 UTC  CROP  P17 P17_c01.jpg scan_box=1310,1238,1434,1340 size=700x576
2026-12-03 15:36:54 UTC  CROP  P17 P17_c02.jpg scan_box=877,1233,1172,1344 size=700x263
2026-12-03 15:36:55 UTC  CROP  P18 P18_c01.jpg scan_box=444,1441,546,1533 size=700x631
2026-12-03 15:36:55 UTC  CROP  P20 P20_c01.jpg scan_box=494,1754,565,1819 size=700x641
2026-12-03 15:36:56 UTC  CROP  P24 P24_c01.jpg scan_box=636,2171,1001,2289 size=700x226
2026-12-03 15:38:46 UTC  READINGS  places=10 letters=10 seen_sha256=0a94a1c8b4ada67be2e2853ec67a4a8879fdf58b81c5143fc2acc80cf1beba62
2026-12-03 15:39:44 UTC  CROP  P04 P04_c02.jpg scan_box=922,198,1200,269 size=700x179
2026-12-03 15:39:44 UTC  CROP  P05 P05_c03.jpg scan_box=262,359,330,436 size=618x700
2026-12-03 15:39:44 UTC  CROP  P14 P14_c02.jpg scan_box=791,663,907,748 size=700x513
2026-12-03 15:41:36 UTC  APPLY  places=10 changed=9 page_sha256=23647b379bc1b4069c300750d3150c65cf8e79800e6b1733257cfeb7e4de0e9e answers_sha256=d556ef50a326b571d1c7a40eb0d80d547f94e7db0132207df92e7e3bdbce954d unknown_commands=0
2026-12-03 15:41:36 UTC  DONE  all conditions hold
2026-12-03 16:01:52 UTC  DONE  all conditions hold
```
