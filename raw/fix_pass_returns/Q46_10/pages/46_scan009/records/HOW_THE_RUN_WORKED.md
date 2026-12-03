# How the run worked: Q46_10_46_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_10_46_009

Page: cote 46, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 14:56:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:20 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=8
2026-12-03 14:54:25 UTC  CROP  P02 P02_c01.jpg scan_box=1240,181,1385,277 size=700x463
2026-12-03 14:54:25 UTC  CROP  P05 P05_c01.jpg scan_box=1286,371,1421,477 size=700x550
2026-12-03 14:54:25 UTC  CROP  P06 P06_c01.jpg scan_box=796,732,894,859 size=540x700
2026-12-03 14:54:26 UTC  CROP  P06 P06_c02.jpg scan_box=891,730,1008,821 size=700x544
2026-12-03 14:54:26 UTC  CROP  P07 P07_c01.jpg scan_box=211,840,447,970 size=700x386 on=page.jpg
2026-12-03 14:54:26 UTC  CROP  P08 P08_c01.jpg scan_box=1003,1440,1258,1514 size=700x203
2026-12-03 14:54:26 UTC  CROP  P03 P03_c01.jpg scan_box=807,293,1026,389 size=700x307
2026-12-03 14:54:54 UTC  READINGS  places=5 letters=10 seen_sha256=c579dfd4bba9881d73d7630ccf672379952631110bdc579ac456a80950196a5b
2026-12-03 14:56:32 UTC  APPLY  places=5 changed=3 page_sha256=140f63ef6435d26c73c21a41f8d4cac6cebaa71bd35f61cf570df890d42f0fdf answers_sha256=2780d921f06cc42913c6d11175045a899b407179da28d6df0863c8c5b62cb34e unknown_commands=0
2026-12-03 14:56:32 UTC  DONE  all conditions hold
```
