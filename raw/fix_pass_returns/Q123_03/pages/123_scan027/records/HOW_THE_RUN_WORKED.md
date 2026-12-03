# How the run worked: Q123_03_123_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_03_123_027

Page: cote 123, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:13 UTC  PLACES  places=2 pictures=1 his=1 placed_by_map=1
2026-12-03 15:18:24 UTC  CROP  P01 P01_c01.jpg scan_box=433,73,956,336 size=700x352
2026-12-03 15:18:24 UTC  CROP  P01 P01_c02.jpg scan_box=639,391,1264,523 size=700x148
2026-12-03 15:18:24 UTC  CROP  P02 P02_c01.jpg scan_box=1272,919,1657,1223 size=700x553 on=G01
2026-12-03 15:18:24 UTC  CROP  P01 P01_c03.jpg scan_box=443,557,1140,796 size=700x240
2026-12-03 15:19:15 UTC  READINGS  places=2 letters=3 seen_sha256=693213c3931e3910a60676b99dd6d126fbdabc5a9c8b60a84ae6920624ea5ba2
2026-12-03 15:22:45 UTC  APPLY  places=2 changed=2 page_sha256=a77dbd4a5f5fe1f6b459388ac7acf4722dfbfa9d2df9aeecb28f0fa87cb666e8 answers_sha256=db2dfe1281a0c4b89b5d8852c1f0b51e256f66fe25f22d965ebe1bc5579b36d8 unknown_commands=0
2026-12-03 15:22:45 UTC  DONE  all conditions hold
```
