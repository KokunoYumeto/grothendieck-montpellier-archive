# How the run worked: FIXA32_79_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_031

Page: cote 79, scan 31. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:16 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=5
2026-12-01 15:23:33 UTC  CROP  P02 P02_c01.jpg scan_box=1017,177,1215,297 size=700x424
2026-12-01 15:23:33 UTC  CROP  P03 P03_c01.jpg scan_box=458,438,593,534 size=700x498
2026-12-01 15:23:33 UTC  CROP  P04 P04_c01.jpg scan_box=315,569,453,673 size=700x528
2026-12-01 15:23:33 UTC  CROP  P04 P04_c02.jpg scan_box=577,564,958,682 size=700x217
2026-12-01 15:23:34 UTC  CROP  P04 P04_c03.jpg scan_box=901,579,1154,670 size=700x252
2026-12-01 15:23:34 UTC  CROP  P04 P04_c04.jpg scan_box=1062,568,1330,672 size=700x272
2026-12-01 15:23:34 UTC  CROP  P07 P07_c01.jpg scan_box=774,1222,908,1316 size=700x491
2026-12-01 15:23:34 UTC  CROP  P10 P10_c01.jpg scan_box=357,1997,711,2080 size=700x164
2026-12-01 15:24:10 UTC  READINGS  places=5 letters=8 seen_sha256=36926963cb5474b70870fdf247c7508ea96181300868416417de19310e1a2833
2026-12-01 15:25:12 UTC  APPLY  places=5 changed=2 page_sha256=bd62c6390d34c24590cec8de1a76b205a3928f9171dd0de911c69ebf4e72edf8 answers_sha256=bbd3866afb13036fb2b46c0bc0d582755760705660a9edfbbd2cc27dde474955 unknown_commands=0
2026-12-01 15:25:43 UTC  DONE  all conditions hold
2026-12-01 15:33:19 UTC  DONE  all conditions hold
```
