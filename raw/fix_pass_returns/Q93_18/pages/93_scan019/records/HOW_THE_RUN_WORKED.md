# How the run worked: Q93_18_93_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_18_93_019

Page: cote 93, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| medium | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| changed, without a close-up | 1 |

Changed without a close-up: X01 (none (G04 x1.00)).

## The log

```
2026-12-03 08:36:45 UTC  PLACES  places=2 pictures=7 his=0 placed_by_map=16
2026-12-03 08:38:42 UTC  CROP  P13 P13_c01.jpg scan_box=1228,1587,1504,1701 size=700x289
2026-12-03 08:38:42 UTC  CROP  P18 P18_c01.jpg scan_box=930,1916,983,1984 size=546x700 on=G07
2026-12-03 08:38:42 UTC  CROP  P01 P01_c01.jpg scan_box=656,235,779,301 size=700x376
2026-12-03 08:39:36 UTC  READINGS  places=2 letters=2 seen_sha256=bb59d616ec4f4d9c8b614268d49c90a376680c039a2dad0c687c31267a9dd6c2
2026-12-03 08:40:06 UTC  CROP  X01 X01_c01.jpg scan_box=913,359,1526,428 size=700x79 on=page.jpg
2026-12-03 08:45:53 UTC  APPLY  places=2 changed=3 page_sha256=9634962c107c3b706d59e7ab99cfb86d2442651561bcb4c5b8f2dd6902d18a48 answers_sha256=c8b155071d17f347956bac4464d2285391b603110599ccbb396da105efbe2973 unknown_commands=0
2026-12-03 08:46:56 UTC  DONE  all conditions hold
2026-12-03 08:47:15 UTC  DONE  all conditions hold
```
