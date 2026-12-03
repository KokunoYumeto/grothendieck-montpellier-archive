# How the run worked: Q157x4_40_157-4_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_40_157-4_201

Page: cote 157-4, scan 201. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:32 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-03 15:47:35 UTC  CROP  P01 P01_c01.jpg scan_box=240,109,359,196 size=700x512
2026-12-03 15:47:35 UTC  CROP  P02 P02_c01.jpg scan_box=590,249,1059,363 size=700x170
2026-12-03 15:47:36 UTC  CROP  P02 P02_c02.jpg scan_box=1057,241,1586,335 size=700x124
2026-12-03 15:47:36 UTC  CROP  P03 P03_c01.jpg scan_box=509,1161,618,1224 size=700x405
2026-12-03 15:47:36 UTC  CROP  P04 P04_c01.jpg scan_box=483,1236,699,1338 size=700x331
2026-12-03 15:47:37 UTC  CROP  P04 P04_c02.jpg scan_box=926,1180,1294,1310 size=700x247
2026-12-03 15:47:37 UTC  CROP  P04 P04_c03.jpg scan_box=1375,1175,1599,1256 size=700x253
2026-12-03 15:47:37 UTC  CROP  P05 P05_c01.jpg scan_box=576,1453,719,1541 size=700x431
2026-12-03 15:47:37 UTC  CROP  P06 P06_c01.jpg scan_box=293,1869,443,1948 size=700x369
2026-12-03 15:47:38 UTC  CROP  P07 P07_c01.jpg scan_box=1334,2044,1628,2154 size=700x262
2026-12-03 15:47:38 UTC  CROP  P08 P08_c01.jpg scan_box=496,2161,883,2274 size=700x204
2026-12-03 15:47:38 UTC  CROP  P09 P09_c01.jpg scan_box=1116,2235,1490,2330 size=700x178
2026-12-03 15:48:56 UTC  READINGS  places=9 letters=9 seen_sha256=5670f26d5acbbe742f030ec102f0ced8668a5463a2171b9067ecf529098fe4af
2026-12-03 15:51:21 UTC  CROP  X01 X01_c01.jpg scan_box=912,116,1003,169 size=700x408 on=G01
2026-12-03 15:52:11 UTC  APPLY  places=9 changed=8 page_sha256=729980f7d6f5843729b8794061e3a75bc2b571f26c89f76515598d312717c433 answers_sha256=97a856a171a9241b633bc71ad5df390f71dabbe2241f312c2b08e8d453d16538 unknown_commands=0
2026-12-03 15:52:11 UTC  DONE  all conditions hold
2026-12-03 16:04:14 UTC  APPLY  places=9 changed=8 page_sha256=dd360cd820647569a648e87866f4637d1f29b7587f216033b97520c9e515ba3b answers_sha256=9c641f3325995610a4f4c1d39e271d69d0b395f8569621d27662d4c3fb254cb4 unknown_commands=0
2026-12-03 16:04:15 UTC  DONE  all conditions hold
2026-12-03 16:20:48 UTC  DONE  all conditions hold
```
