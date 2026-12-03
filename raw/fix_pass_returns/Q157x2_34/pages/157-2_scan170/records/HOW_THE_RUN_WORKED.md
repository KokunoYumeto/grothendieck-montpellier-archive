# How the run worked: Q157x2_34_157-2_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_34_157-2_170

Page: cote 157-2, scan 170. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:44 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=14
2026-12-03 15:52:30 UTC  CROP  P01 P01_c01.jpg scan_box=199,59,766,167 size=700x133 on=page.jpg
2026-12-03 15:52:31 UTC  CROP  P02 P02_c01.jpg scan_box=1093,213,1173,291 size=700x682
2026-12-03 15:52:31 UTC  CROP  P06 P06_c01.jpg scan_box=1391,746,1469,797 size=700x458
2026-12-03 15:52:31 UTC  CROP  P07 P07_c01.jpg scan_box=1165,890,1228,959 size=639x700
2026-12-03 15:52:31 UTC  CROP  P12 P12_c01.jpg scan_box=362,2196,461,2266 size=700x495
2026-12-03 15:52:32 UTC  CROP  P12 P12_c02.jpg scan_box=673,2195,812,2269 size=700x373
2026-12-03 15:52:32 UTC  CROP  P13 P13_c01.jpg scan_box=841,2183,958,2253 size=700x419
2026-12-03 15:53:02 UTC  READINGS  places=6 letters=6 seen_sha256=753bbbe886602ae3cc08b964a8275c9906a53a6326d5040fda80594a32fe01d0
2026-12-03 15:54:04 UTC  CROP  X01 X01_c01.jpg scan_box=1427,1813,1675,1989 size=700x497 on=page.jpg
2026-12-03 15:54:33 UTC  APPLY  places=6 changed=5 page_sha256=9b36a8e85328f5ef2494aade01259b12cd33dfc2048e6695d64d387375f274ef answers_sha256=21a4621b5fd9846d19d35cd7751cd85bd85b6d08bcefb3e49e8d5df6b3eb3a0f unknown_commands=0
2026-12-03 15:54:34 UTC  DONE  all conditions hold
```
