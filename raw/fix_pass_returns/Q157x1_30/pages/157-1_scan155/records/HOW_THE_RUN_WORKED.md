# How the run worked: Q157x1_30_157-1_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_30_157-1_155

Page: cote 157-1, scan 155. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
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
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:51 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:29:54 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:31:13 UTC  CROP  P02 P02_c01.jpg scan_box=1256,55,1489,156 size=700x303
2026-12-03 15:31:13 UTC  CROP  P04 P04_c01.jpg scan_box=251,300,602,399 size=700x197
2026-12-03 15:31:13 UTC  CROP  P05 P05_c01.jpg scan_box=767,341,895,438 size=700x530
2026-12-03 15:31:14 UTC  CROP  P06 P06_c01.jpg scan_box=1034,323,1445,426 size=700x175
2026-12-03 15:31:14 UTC  CROP  P07 P07_c01.jpg scan_box=325,501,527,581 size=700x277
2026-12-03 15:31:14 UTC  CROP  P08 P08_c01.jpg scan_box=489,631,1019,767 size=700x180
2026-12-03 15:31:14 UTC  CROP  P12 P12_c01.jpg scan_box=572,1843,966,1971 size=700x227
2026-12-03 15:31:15 UTC  CROP  P13 P13_c01.jpg scan_box=1263,1805,1424,1939 size=700x583
2026-12-03 15:31:15 UTC  CROP  P15 P15_c01.jpg scan_box=658,2248,779,2326 size=700x451
2026-12-03 15:31:15 UTC  CROP  P16 P16_c01.jpg scan_box=956,2251,1292,2356 size=700x219
2026-12-03 15:31:15 UTC  CROP  P17 P17_c01.jpg scan_box=1339,2188,1642,2347 size=700x367
2026-12-03 15:31:16 UTC  CROP  X01 X01_c01.jpg scan_box=710,281,840,346 size=700x350 on=G01
2026-12-03 15:31:16 UTC  CROP  X02 X02_c01.jpg scan_box=3,367,335,687 size=700x675 on=page.jpg
2026-12-03 15:33:20 UTC  READINGS  places=11 letters=11 seen_sha256=3571768629fc9b96e91db2b28755faf4e6b2ede63ff015a7ee6c28a58751d4ec
2026-12-03 15:37:57 UTC  APPLY  places=11 changed=8 page_sha256=6781ab3593d19df9e11669be95fe8f8a22978d65c891e7eac4b1ac3dcceb9344 answers_sha256=134faf5dfaa35d2cf87219dc5fa549d6fad7e9cc355dd42f5e992ff697c17a8b unknown_commands=0
2026-12-03 15:37:57 UTC  DONE  all conditions hold
2026-12-03 15:39:58 UTC  DONE  all conditions hold
```
