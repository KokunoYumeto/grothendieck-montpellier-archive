# How the run worked: Q157x1_49_157-1_250

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_49_157-1_250

Page: cote 157-1, scan 250. Written by tools/done.py from out/progress.log, 2026-12-03 21:30:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 21:23:40 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-03 21:24:54 UTC  CROP  P01 P01_c01.jpg scan_box=1519,359,1642,434 size=700x427
2026-12-03 21:24:54 UTC  CROP  P02 P02_c01.jpg scan_box=760,489,1255,611 size=700x173
2026-12-03 21:24:54 UTC  CROP  P03 P03_c01.jpg scan_box=1128,712,1397,809 size=700x252
2026-12-03 21:24:55 UTC  CROP  P04 P04_c01.jpg scan_box=344,828,457,914 size=700x533
2026-12-03 21:24:55 UTC  CROP  P05 P05_c01.jpg scan_box=1101,913,1213,991 size=700x488
2026-12-03 21:24:55 UTC  CROP  P08 P08_c01.jpg scan_box=554,1339,717,1422 size=700x356
2026-12-03 21:24:55 UTC  CROP  P10 P10_c01.jpg scan_box=579,1997,944,2183 size=700x357
2026-12-03 21:24:55 UTC  CROP  P10 P10_c02.jpg scan_box=1088,2016,1247,2110 size=700x414
2026-12-03 21:24:55 UTC  CROP  P11 P11_c01.jpg scan_box=1050,2239,1242,2316 size=700x281
2026-12-03 21:24:56 UTC  CROP  P10 P10_c03.jpg scan_box=1257,2063,1665,2215 size=700x261 on=page.jpg
2026-12-03 21:26:31 UTC  READINGS  places=8 letters=8 seen_sha256=c639df32433751e81a2c073a3b683fa414eeda8c71b21b1b909818821a8e7958
2026-12-03 21:29:31 UTC  APPLY  places=8 changed=4 page_sha256=dc3760a6d48f4dab7d3d4eeaf30c906a82bbbd7c267aadbdb31064597a154710 answers_sha256=2077b36ea5f70675cbd36a4c06f3f7453455f8a451afb365260f857a0eefded1 unknown_commands=0
2026-12-03 21:29:31 UTC  DONE  all conditions hold
2026-12-03 21:30:14 UTC  DONE  all conditions hold
```
