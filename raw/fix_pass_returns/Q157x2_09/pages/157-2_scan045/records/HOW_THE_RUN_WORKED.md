# How the run worked: Q157x2_09_157-2_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_09_157-2_045

Page: cote 157-2, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:42 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-03 15:38:37 UTC  CROP  P01 P01_c01.jpg scan_box=400,116,488,194 size=700x620
2026-12-03 15:38:37 UTC  CROP  P02 P02_c01.jpg scan_box=1182,93,1311,166 size=700x396
2026-12-03 15:38:37 UTC  CROP  P03 P03_c01.jpg scan_box=1427,85,1505,172 size=628x700
2026-12-03 15:38:38 UTC  CROP  P06 P06_c01.jpg scan_box=579,352,709,426 size=700x398
2026-12-03 15:38:38 UTC  CROP  P07 P07_c01.jpg scan_box=648,527,1053,621 size=700x162
2026-12-03 15:38:38 UTC  CROP  P10 P10_c01.jpg scan_box=867,836,941,895 size=700x558
2026-12-03 15:38:38 UTC  CROP  P12 P12_c01.jpg scan_box=1305,1061,1557,1172 size=700x308
2026-12-03 15:38:39 UTC  CROP  P13 P13_c01.jpg scan_box=857,1216,954,1315 size=686x700
2026-12-03 15:38:39 UTC  CROP  P13 P13_c02.jpg scan_box=949,1229,1059,1320 size=700x579
2026-12-03 15:38:39 UTC  CROP  P14 P14_c01.jpg scan_box=264,1386,403,1465 size=700x398
2026-12-03 15:38:40 UTC  CROP  P19 P19_c01.jpg scan_box=695,2240,824,2318 size=700x423
2026-12-03 15:38:40 UTC  CROP  P08 P08_c01.jpg scan_box=1239,506,1459,611 size=700x334
2026-12-03 15:40:05 UTC  READINGS  places=10 letters=10 seen_sha256=35d99fa0fb523f70e09828ffb3a6b10dc195474cb965ed513c363c073d50afdf
2026-12-03 15:42:04 UTC  APPLY  places=10 changed=9 page_sha256=cdd428012401af27d0be4faf3508b9b58fdde9a57d0438786c9d9d335fbd22d8 answers_sha256=6527948737d6e6ed7a6603c99a53df2390fb90f468e5e37dc6f03101cff0a486 unknown_commands=0
2026-12-03 15:42:04 UTC  DONE  all conditions hold
2026-12-03 15:56:28 UTC  DONE  all conditions hold
```
