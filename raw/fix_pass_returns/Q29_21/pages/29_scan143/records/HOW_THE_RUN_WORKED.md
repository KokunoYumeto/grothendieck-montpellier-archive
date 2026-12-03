# How the run worked: Q29_21_29_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_21_29_143

Page: cote 29, scan 143. Written by tools/done.py from out/progress.log, 2026-12-03 11:57:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:22 UTC  PLACES  places=11 pictures=4 his=2 placed_by_map=13
2026-12-03 11:54:56 UTC  CROP  P01 P01_c01.jpg scan_box=209,46,498,138 size=700x223
2026-12-03 11:54:56 UTC  CROP  P02 P02_c01.jpg scan_box=544,189,794,286 size=700x272
2026-12-03 11:54:57 UTC  CROP  P02 P02_c02.jpg scan_box=849,188,1242,273 size=700x151
2026-12-03 11:54:57 UTC  CROP  P05 P05_c01.jpg scan_box=723,543,943,624 size=700x258
2026-12-03 11:54:57 UTC  CROP  P06 P06_c01.jpg scan_box=657,726,782,792 size=700x370
2026-12-03 11:54:57 UTC  CROP  P08 P08_c01.jpg scan_box=690,834,893,894 size=700x207
2026-12-03 11:54:57 UTC  CROP  P11 P11_c01.jpg scan_box=521,1392,655,1469 size=700x402
2026-12-03 11:54:57 UTC  CROP  P12 P12_c01.jpg scan_box=481,1457,654,1542 size=700x344
2026-12-03 11:54:57 UTC  CROP  P13 P13_c01.jpg scan_box=1437,1515,1556,1589 size=700x435
2026-12-03 11:54:58 UTC  CROP  P10 P10_c01.jpg scan_box=617,1302,695,1366 size=700x574
2026-12-03 11:55:28 UTC  READINGS  places=11 letters=22 seen_sha256=77e730555e5a39adda12f4c43b2abb847bc7900ce2b44061b5185d4be10c2b5e
2026-12-03 11:56:30 UTC  CROP  X01 X01_c01.jpg scan_box=1269,624,1549,716 size=700x230 on=G03
2026-12-03 11:56:30 UTC  CROP  X02 X02_c01.jpg scan_box=925,1245,1633,1284 size=700x39 on=page.jpg
2026-12-03 11:57:40 UTC  APPLY  places=11 changed=6 page_sha256=450451c149502673ec80f7b2b96ce8d78368f27d87c654e43cb52ea1c7ac3226 answers_sha256=81cade24412f0af7d75c34e4ad8961332261f58e0c04be260183aed05efd7e2b unknown_commands=0
2026-12-03 11:57:40 UTC  DONE  all conditions hold
```
