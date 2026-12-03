# How the run worked: Q157x1_04_157-1_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_04_157-1_021

Page: cote 157-1, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 18:33:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:29:40 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=18
2026-12-03 18:30:22 UTC  CROP  P01 P01_c01.jpg scan_box=1136,42,1526,137 size=700x171
2026-12-03 18:30:22 UTC  CROP  P13 P13_c01.jpg scan_box=457,1585,587,1665 size=700x431
2026-12-03 18:30:22 UTC  CROP  P14 P14_c01.jpg scan_box=1061,1920,1186,1994 size=700x414
2026-12-03 18:30:22 UTC  CROP  P18 P18_c01.jpg scan_box=1577,2214,1659,2294 size=700x683 on=G05
2026-12-03 18:30:37 UTC  READINGS  places=3 letters=3 seen_sha256=254c5487d160114b7397a6ec7a9d7343aa372db4d74366f41852fb15dc94bcf8
2026-12-03 18:31:25 UTC  CROP  X01 X01_c01.jpg scan_box=614,753,719,824 size=700x473 on=G02
2026-12-03 18:33:15 UTC  APPLY  places=3 changed=4 page_sha256=37e391bed9476749b29f0bd21029c193e3722283277a581402c7f9a39b270221 answers_sha256=6332a2bc86f9c37ec4ace7826944ebc7f8095a3faa509c1ed478aa6524c7978d unknown_commands=0
2026-12-03 18:33:15 UTC  DONE  all conditions hold
2026-12-03 18:33:47 UTC  DONE  all conditions hold
```
