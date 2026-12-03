# How the run worked: Q157x5_47_157-5_237

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_47_157-5_237

Page: cote 157-5, scan 237. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:55 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 15:37:31 UTC  CROP  P01 P01_c01.jpg scan_box=931,121,1332,221 size=700x175
2026-12-03 15:37:31 UTC  CROP  P02 P02_c01.jpg scan_box=1393,318,1619,407 size=700x276
2026-12-03 15:37:32 UTC  CROP  P03 P03_c01.jpg scan_box=347,437,534,522 size=700x318
2026-12-03 15:37:32 UTC  CROP  P04 P04_c01.jpg scan_box=558,451,705,509 size=700x276
2026-12-03 15:37:32 UTC  CROP  P05 P05_c01.jpg scan_box=321,499,439,612 size=700x670
2026-12-03 15:37:32 UTC  CROP  P06 P06_c01.jpg scan_box=1460,471,1608,562 size=700x430
2026-12-03 15:37:33 UTC  CROP  P12 P12_c01.jpg scan_box=700,1180,955,1282 size=700x280
2026-12-03 15:37:33 UTC  CROP  P13 P13_c01.jpg scan_box=1258,1432,1538,1536 size=700x260
2026-12-03 15:37:34 UTC  CROP  P18 P18_c01.jpg scan_box=1302,2102,1503,2199 size=700x338
2026-12-03 15:37:34 UTC  CROP  P20 P20_c01.jpg scan_box=1551,2177,1648,2284 size=635x700
2026-12-03 15:38:30 UTC  READINGS  places=10 letters=10 seen_sha256=93735ab9f840a8440409f53f34cc6b08f0762ccedfd062bd8c18db6cba52ecf3
2026-12-03 15:39:37 UTC  CROP  X01 X01_c01.jpg scan_box=565,355,839,432 size=700x197 on=G02
2026-12-03 15:39:37 UTC  CROP  X02 X02_c01.jpg scan_box=1373,936,1615,1045 size=700x315 on=G03
2026-12-03 15:39:38 UTC  CROP  X03 X03_c01.jpg scan_box=1129,2183,1236,2271 size=700x576 on=G04
2026-12-03 15:39:38 UTC  CROP  X04 X04_c01.jpg scan_box=823,1957,995,2069 size=700x456 on=G04
2026-12-03 15:41:23 UTC  APPLY  places=10 changed=13 page_sha256=0a4996fc05d7a9420da5188671cc2ab9689131c7cfa0add8e4b60aaf731d5a21 answers_sha256=26695be3bc8739d9ec2812fb6be537681f8bb156370e70de07a9311aa9502a47 unknown_commands=0
2026-12-03 15:41:23 UTC  DONE  all conditions hold
```
