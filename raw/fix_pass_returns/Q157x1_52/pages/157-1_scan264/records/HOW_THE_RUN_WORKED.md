# How the run worked: Q157x1_52_157-1_264

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_52_157-1_264

Page: cote 157-1, scan 264. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-03 15:59:04 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=18
2026-12-03 16:00:12 UTC  CROP  P01 P01_c01.jpg scan_box=312,99,445,163 size=700x337
2026-12-03 16:00:13 UTC  CROP  P02 P02_c01.jpg scan_box=766,103,944,181 size=700x307
2026-12-03 16:00:13 UTC  CROP  P03 P03_c01.jpg scan_box=837,170,952,282 size=700x682
2026-12-03 16:00:13 UTC  CROP  P04 P04_c01.jpg scan_box=588,849,671,920 size=700x599
2026-12-03 16:00:13 UTC  CROP  P05 P05_c01.jpg scan_box=746,1115,1166,1200 size=700x142
2026-12-03 16:00:13 UTC  CROP  P06 P06_c01.jpg scan_box=675,1489,797,1573 size=700x482
2026-12-03 16:00:14 UTC  CROP  P09 P09_c01.jpg scan_box=446,1863,560,1971 size=700x663
2026-12-03 16:00:14 UTC  CROP  P11 P11_c01.jpg scan_box=739,2008,1000,2113 size=700x282
2026-12-03 16:00:14 UTC  CROP  P12 P12_c01.jpg scan_box=1328,1980,1666,2072 size=700x191
2026-12-03 16:00:14 UTC  CROP  P18 P18_c01.jpg scan_box=1166,2262,1668,2355 size=700x130
2026-12-03 16:01:32 UTC  READINGS  places=8 letters=8 seen_sha256=03fdf27f039c8607f46bf28b713c721e1a6436d660ebc248d0fd7eb2818f60ad
2026-12-03 16:02:56 UTC  CROP  X02 X02_c01.jpg scan_box=477,2297,561,2346 size=700x408 on=G05
2026-12-03 16:04:14 UTC  APPLY  places=8 changed=7 page_sha256=64c14539fd65e7f67260dc7791f31f7e039e1d939664c4eb7840bc1d08876d09 answers_sha256=78230993d269689b5f03c1b62cd7d54f757df57cbd1e4c9a985968aa57f28d6c unknown_commands=0
2026-12-03 16:04:14 UTC  DONE  all conditions hold
2026-12-03 16:14:47 UTC  DONE  all conditions hold
```
