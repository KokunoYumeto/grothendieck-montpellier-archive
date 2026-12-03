# How the run worked: Q157x5a_16_157-5_606

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_16_157-5_606

Page: cote 157-5, scan 606. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:37 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=27
2026-12-03 15:17:54 UTC  CROP  P02 P02_c01.jpg scan_box=360,374,555,462 size=700x316
2026-12-03 15:17:55 UTC  CROP  P04 P04_c01.jpg scan_box=857,341,1062,466 size=700x427
2026-12-03 15:17:55 UTC  CROP  P05 P05_c01.jpg scan_box=1345,434,1492,532 size=700x467
2026-12-03 15:17:55 UTC  CROP  P06 P06_c01.jpg scan_box=1262,515,1373,623 size=700x681
2026-12-03 15:17:55 UTC  CROP  P07 P07_c01.jpg scan_box=262,644,355,750 size=614x700
2026-12-03 15:17:56 UTC  CROP  P08 P08_c01.jpg scan_box=365,649,647,737 size=700x218
2026-12-03 15:17:56 UTC  CROP  P09 P09_c01.jpg scan_box=1360,548,1667,723 size=700x399 on=G01
2026-12-03 15:17:56 UTC  CROP  P10 P10_c01.jpg scan_box=255,886,412,968 size=700x366
2026-12-03 15:17:56 UTC  CROP  P14 P14_c01.jpg scan_box=1381,1023,1519,1103 size=700x406
2026-12-03 15:17:57 UTC  CROP  P18 P18_c01.jpg scan_box=426,1445,659,1542 size=700x291
2026-12-03 15:17:57 UTC  CROP  P20 P20_c01.jpg scan_box=1423,1508,1513,1598 size=700x700
2026-12-03 15:17:57 UTC  CROP  P21 P21_c01.jpg scan_box=331,1621,521,1701 size=700x295
2026-12-03 15:17:57 UTC  CROP  P22 P22_c01.jpg scan_box=317,1644,855,1817 size=700x225
2026-12-03 15:17:58 UTC  CROP  P27 P27_c01.jpg scan_box=647,2247,1099,2358 size=700x172
2026-12-03 15:17:58 UTC  CROP  P17 P17_c01.jpg scan_box=1004,1359,1415,1475 size=700x198 on=G04
2026-12-03 15:17:58 UTC  CROP  P23 P23_c01.jpg scan_box=597,1687,988,1837 size=700x269 on=G04
2026-12-03 15:19:24 UTC  READINGS  places=14 letters=14 seen_sha256=896511a196f999c48d4ac06e3e01d5eebdd1630bca64799237098617e8d0555e
2026-12-03 15:21:32 UTC  APPLY  places=14 changed=9 page_sha256=e3919ee2114b3168c9573c1f65957f998f768a30621e0eedd143ff52c9062f70 answers_sha256=e8c630c84a0515312ed6e6c15fbcc77f8033a78f2a6d59aa109bee63c08a70ad unknown_commands=0
2026-12-03 15:21:32 UTC  DONE  all conditions hold
```
