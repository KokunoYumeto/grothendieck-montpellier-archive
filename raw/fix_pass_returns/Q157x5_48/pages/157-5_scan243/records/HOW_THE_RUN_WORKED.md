# How the run worked: Q157x5_48_157-5_243

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_48_157-5_243

Page: cote 157-5, scan 243. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-03 15:45:09 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=7
2026-12-03 15:45:33 UTC  CROP  P01 P01_c01.jpg scan_box=1407,64,1537,146 size=700x442
2026-12-03 15:45:33 UTC  CROP  P02 P02_c01.jpg scan_box=558,1068,718,1172 size=700x455
2026-12-03 15:45:34 UTC  CROP  P03 P03_c01.jpg scan_box=1284,1229,1478,1332 size=700x372
2026-12-03 15:45:34 UTC  CROP  P05 P05_c01.jpg scan_box=235,1795,555,1937 size=700x311
2026-12-03 15:45:34 UTC  CROP  P07 P07_c01.jpg scan_box=1411,2249,1557,2336 size=700x417
2026-12-03 15:46:36 UTC  CROP  P08 P08_c01.jpg scan_box=1101,650,1652,861 size=700x268 on=page.jpg
2026-12-03 15:47:35 UTC  READINGS  places=6 letters=6 seen_sha256=a14cd49d0b7a4298d06a1f317a738ab387a7be55303a7b8a6b40390c194e4495
2026-12-03 15:48:58 UTC  CROP  P02 P02_c02.jpg scan_box=513,90,577,154 size=700x700 on=G01
2026-12-03 15:48:58 UTC  CROP  P08 P08_c02.jpg scan_box=1225,781,1508,853 size=700x178 on=page.jpg
2026-12-03 15:50:52 UTC  APPLY  places=6 changed=7 page_sha256=8b12072037dcafdd83bf47d00daecf9b4bf9c6e025e9366d8657e82a0ddd1582 answers_sha256=523829698dab270b3c4c7c7e883c36bdea7a8af8688f3cf57417c1c84709eaf4 unknown_commands=0
2026-12-03 15:50:52 UTC  DONE  all conditions hold
2026-12-03 16:06:58 UTC  DONE  all conditions hold
```
