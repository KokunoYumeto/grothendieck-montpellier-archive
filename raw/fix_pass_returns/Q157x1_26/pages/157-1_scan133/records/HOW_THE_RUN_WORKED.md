# How the run worked: Q157x1_26_157-1_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_26_157-1_133

Page: cote 157-1, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:31 UTC  PLACES  places=11 pictures=1 his=0 placed_by_map=11
2026-12-03 15:15:13 UTC  CROP  P01 P01_c01.jpg scan_box=567,32,1116,130 size=700x125
2026-12-03 15:15:13 UTC  CROP  P02 P02_c01.jpg scan_box=779,115,815,161 size=548x700
2026-12-03 15:15:13 UTC  CROP  P03 P03_c01.jpg scan_box=299,169,393,227 size=700x432
2026-12-03 15:15:14 UTC  CROP  P04 P04_c01.jpg scan_box=726,143,824,217 size=700x529
2026-12-03 15:15:14 UTC  CROP  P05 P05_c01.jpg scan_box=1113,147,1173,212 size=646x700
2026-12-03 15:15:14 UTC  CROP  P06 P06_c01.jpg scan_box=1439,104,1514,180 size=691x700
2026-12-03 15:15:14 UTC  CROP  P07 P07_c01.jpg scan_box=617,309,734,378 size=700x413
2026-12-03 15:15:14 UTC  CROP  P08 P08_c01.jpg scan_box=802,306,847,363 size=553x700
2026-12-03 15:15:15 UTC  CROP  P09 P09_c01.jpg scan_box=1041,285,1131,359 size=700x576
2026-12-03 15:15:15 UTC  CROP  P10 P10_c01.jpg scan_box=315,432,760,532 size=700x157
2026-12-03 15:15:15 UTC  CROP  P11 P11_c01.jpg scan_box=560,497,979,604 size=700x179
2026-12-03 15:15:15 UTC  CROP  P11 P11_c02.jpg scan_box=998,475,1169,555 size=700x327
2026-12-03 15:16:45 UTC  READINGS  places=11 letters=11 seen_sha256=342523222535f62e9c5bc367c4c0269538dd4539d854baea0cc403b3a4d815d1
2026-12-03 15:18:11 UTC  CROP  P05 P05_c02.jpg scan_box=1113,146,1241,204 size=700x317
2026-12-03 15:20:17 UTC  APPLY  places=11 changed=11 page_sha256=ab7ff95a9b3431716c59f0d796b4e68a2699376f727ee84e4d2e1f7dabef5f28 answers_sha256=664f1ad81011af7009e8292a833540035018a0918d04b0fee0c00d93e081089c unknown_commands=0
2026-12-03 15:20:17 UTC  DONE  all conditions hold
2026-12-03 15:20:46 UTC  DONE  all conditions hold
```
