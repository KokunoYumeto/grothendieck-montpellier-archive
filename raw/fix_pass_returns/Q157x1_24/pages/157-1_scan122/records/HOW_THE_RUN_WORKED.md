# How the run worked: Q157x1_24_157-1_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_24_157-1_122

Page: cote 157-1, scan 122. Written by tools/done.py from out/progress.log, 2026-12-03 21:05:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:54:38 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=8
2026-12-03 20:55:55 UTC  CROP  P01 P01_c01.jpg scan_box=365,77,757,298 size=700x395
2026-12-03 20:55:55 UTC  CROP  P01 P01_c02.jpg scan_box=372,268,771,579 size=700x546
2026-12-03 20:55:55 UTC  CROP  P01 P01_c03.jpg scan_box=1059,118,1393,327 size=700x438
2026-12-03 20:55:55 UTC  CROP  P02 P02_c01.jpg scan_box=671,655,826,758 size=700x465 on=G01
2026-12-03 20:55:56 UTC  CROP  P03 P03_c01.jpg scan_box=227,706,333,967 size=284x700 on=G01
2026-12-03 20:55:56 UTC  CROP  P07 P07_c01.jpg scan_box=1232,1465,1435,1573 size=700x372
2026-12-03 20:58:08 UTC  READINGS  places=4 letters=4 seen_sha256=4517a54f0a2c960fd1b80e241d58f3b678c6e5b38ed1206be6511773f041d429
2026-12-03 21:04:28 UTC  APPLY  places=4 changed=4 page_sha256=6f3da7483033fb216dd362912598892bb2d0cca075069b61c54da6fd239100f6 answers_sha256=d6ec36fcd82e07e7033e817a5a09022b142b6eedf9e938f3508f4824c95ce7d5 unknown_commands=0
2026-12-03 21:04:28 UTC  DONE  all conditions hold
2026-12-03 21:05:07 UTC  DONE  all conditions hold
```
