# How the run worked: Q156x8_25_156-8_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_25_156-8_002

Page: cote 156-8, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:08 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-03 15:36:27 UTC  CROP  P01 P01_c01.jpg scan_box=1382,78,1519,163 size=700x434
2026-12-03 15:36:28 UTC  CROP  P03 P03_c01.jpg scan_box=1190,414,1480,504 size=700x217 on=G01
2026-12-03 15:36:28 UTC  CROP  P03 P03_c02.jpg scan_box=1490,423,1858,536 size=700x215 on=G01
2026-12-03 15:37:05 UTC  READINGS  places=2 letters=2 seen_sha256=7762e49d5ce216b4bc267f52211df5db65114a05370bf7c37d6a51be7e0c1cdf
2026-12-03 15:37:41 UTC  APPLY  places=2 changed=2 page_sha256=3087b9137841cc28df20e49b2922986609d07d2c63982d3de944ba6e3b987895 answers_sha256=abb9f57eb1a9af224f3eb59c1402cee3296c6aa48dc2e9dd62094c377a9e9c89 unknown_commands=0
2026-12-03 15:37:41 UTC  DONE  all conditions hold
2026-12-03 15:45:10 UTC  DONE  all conditions hold
```
