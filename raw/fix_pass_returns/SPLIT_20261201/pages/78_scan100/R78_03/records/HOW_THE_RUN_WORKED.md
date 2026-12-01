# How the run worked: R78_03_78_100

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_03_78_100

Page: cote 78, scan 100. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:44 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-01 17:50:03 UTC  CROP  P02 P02_c01.jpg scan_box=1295,137,1385,221 size=700x653
2026-12-01 17:50:03 UTC  CROP  P06 P06_c01.jpg scan_box=937,1328,1304,1502 size=700x332
2026-12-01 17:50:16 UTC  READINGS  places=2 letters=3 seen_sha256=8a476ea833dfb0085e89abb74c2b6e4a8ec4723455817f65e9976ecbd5875504
2026-12-01 17:50:43 UTC  APPLY  places=2 changed=1 page_sha256=6645e04bf7e6ca8fee9dfb37d2f936fb322ee5b193d230b6f6b0df2c932929d6 answers_sha256=334a313b345bea867cfc2d7f0231d21d1fc0c173fbc2da30f7f3b8e3aaf8b8d3 unknown_commands=0
2026-12-01 17:50:43 UTC  DONE  all conditions hold
2026-12-01 18:11:06 UTC  DONE  all conditions hold
```
