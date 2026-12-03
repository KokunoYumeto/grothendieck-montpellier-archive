# How the run worked: Q156x2_03_156-2_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_03_156-2_014

Page: cote 156-2, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:52 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=12
2026-12-03 15:25:37 UTC  CROP  P03 P03_c01.jpg scan_box=640,249,967,328 size=700x169
2026-12-03 15:25:38 UTC  CROP  P05 P05_c01.jpg scan_box=1331,248,1633,346 size=700x227
2026-12-03 15:25:38 UTC  CROP  P05 P05_c02.jpg scan_box=296,376,518,477 size=700x318
2026-12-03 15:25:38 UTC  CROP  P06 P06_c01.jpg scan_box=283,491,516,571 size=700x240
2026-12-03 15:25:39 UTC  CROP  P08 P08_c01.jpg scan_box=1073,960,1213,1034 size=700x370
2026-12-03 15:25:39 UTC  CROP  P12 P12_c01.jpg scan_box=471,1767,654,1896 size=700x493
2026-12-03 15:25:39 UTC  CROP  P02 P02_c01.jpg scan_box=514,248,646,322 size=700x392 on=G01
2026-12-03 15:25:39 UTC  CROP  P07 P07_c01.jpg scan_box=1396,443,1577,530 size=700x336 on=G01
2026-12-03 15:27:20 UTC  READINGS  places=6 letters=11 seen_sha256=5a5409f6cf091c9c504cca8d448beb59590189c7736e473022a9489a2c6fc349
2026-12-03 15:29:30 UTC  APPLY  places=6 changed=2 page_sha256=128cbedbc9f52f20698d4f40cf38afb666b7305bd7ed7241b08a7734916e1694 answers_sha256=ca7d9909f1142094157640874e708f27d2d3847ca923e418dc32b0df7930b9fb unknown_commands=0
2026-12-03 15:29:30 UTC  DONE  all conditions hold
```
