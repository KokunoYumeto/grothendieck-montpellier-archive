# How the run worked: Q29_01_29_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_01_29_018

Page: cote 29, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 15:16:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:26 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 15:15:54 UTC  CROP  P02 P02_c01.jpg scan_box=26,2073,122,2154 size=700x591 on=page.jpg
2026-12-03 15:16:08 UTC  CROP  P01 P01_c01.jpg scan_box=294,283,566,383 size=700x257 on=page.jpg
2026-12-03 15:16:09 UTC  READINGS  places=1 letters=2 seen_sha256=6a7dc6451b6c9dd23ddcc0d10203250837303b243d5829f21a3962a8207209a3
2026-12-03 15:16:40 UTC  APPLY  places=1 changed=0 page_sha256=9e8e9257b5458e47da48cc73909ef78aa2a295600520413f43773e77de9dd174 answers_sha256=ab05d1de20f16c00430fd89b4a49116378c68694d53dfc8c378c836454dff909 unknown_commands=0
2026-12-03 15:16:41 UTC  DONE  all conditions hold
```
