# How the run worked: Q157x2_60_157-2_300

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_60_157-2_300

Page: cote 157-2, scan 300. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:21 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=30
2026-12-03 15:49:49 UTC  CROP  P01 P01_c01.jpg scan_box=499,162,669,306 size=700x593
2026-12-03 15:49:50 UTC  CROP  P01 P01_c02.jpg scan_box=707,162,932,291 size=700x401
2026-12-03 15:49:50 UTC  CROP  P02 P02_c01.jpg scan_box=540,434,690,519 size=700x397
2026-12-03 15:49:50 UTC  CROP  P04 P04_c01.jpg scan_box=1429,635,1586,714 size=700x352
2026-12-03 15:49:51 UTC  CROP  P05 P05_c01.jpg scan_box=453,821,573,906 size=700x496
2026-12-03 15:49:51 UTC  CROP  P09 P09_c01.jpg scan_box=1208,880,1664,978 size=700x150
2026-12-03 15:49:51 UTC  CROP  P11 P11_c01.jpg scan_box=1335,956,1654,1052 size=700x211
2026-12-03 15:49:52 UTC  CROP  P15 P15_c01.jpg scan_box=563,1329,1021,1416 size=700x133
2026-12-03 15:49:52 UTC  CROP  P16 P16_c01.jpg scan_box=1007,1325,1213,1408 size=700x282
2026-12-03 15:49:52 UTC  CROP  P17 P17_c01.jpg scan_box=340,1472,988,1609 size=700x148
2026-12-03 15:49:52 UTC  CROP  P17 P17_c02.jpg scan_box=1048,1368,1649,1550 size=700x212
2026-12-03 15:49:52 UTC  CROP  P26 P26_c01.jpg scan_box=627,2242,739,2310 size=700x425
2026-12-03 15:49:53 UTC  CROP  P31 P31_c01.jpg scan_box=7,554,471,1129 size=565x700 on=page.jpg
2026-12-03 15:52:04 UTC  CROP  P17 P17_c03.jpg scan_box=1503,1427,1594,1507 size=700x615
2026-12-03 15:52:55 UTC  READINGS  places=11 letters=11 seen_sha256=2eda6356b550b69b26571afb0e8574e6db9a1e541e8b89aa362a630fb80fd7c6
2026-12-03 15:56:48 UTC  APPLY  places=11 changed=9 page_sha256=2bf8c2ed8d034e5db3a31db1b0b5667dc5491d145ab7ee41f8c31ce5d85efc92 answers_sha256=aff644243bac687086d6110cdf0873211a673042ae3333e6892d736a54f371a3 unknown_commands=0
2026-12-03 15:56:48 UTC  DONE  all conditions hold
```
