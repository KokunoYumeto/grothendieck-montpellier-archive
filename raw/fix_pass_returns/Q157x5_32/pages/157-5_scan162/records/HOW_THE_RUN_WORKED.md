# How the run worked: Q157x5_32_157-5_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_32_157-5_162

Page: cote 157-5, scan 162. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:30 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=17
2026-12-03 15:39:01 UTC  CROP  P04 P04_c01.jpg scan_box=647,320,759,403 size=700x519
2026-12-03 15:39:02 UTC  CROP  P04 P04_c02.jpg scan_box=750,313,982,436 size=700x371
2026-12-03 15:39:03 UTC  CROP  P08 P08_c01.jpg scan_box=1021,1270,1342,1393 size=700x268
2026-12-03 15:39:04 UTC  CROP  P13 P13_c01.jpg scan_box=1487,1577,1647,1677 size=700x438
2026-12-03 15:39:05 UTC  CROP  P18 P18_c01.jpg scan_box=25,19,425,515 size=565x700 on=G01
2026-12-03 15:39:06 UTC  CROP  P16 P16_c01.jpg scan_box=1421,1821,1558,1901 size=700x409 on=G05
2026-12-03 15:40:19 UTC  CROP  P18 P18_c02.jpg scan_box=171,71,361,284 size=624x700 on=G01
2026-12-03 15:40:56 UTC  READINGS  places=4 letters=4 seen_sha256=09f5b108fe3f156d4f825e03693496754b9d0f30b5000f74f85e7ddc4c6136f7
2026-12-03 15:42:11 UTC  CROP  P08 P08_c02.jpg scan_box=1419,1076,1551,1159 size=700x440 on=G04
2026-12-03 15:43:26 UTC  APPLY  places=4 changed=4 page_sha256=ce0a6ce15ba837987ef864b906ca371a4c8700b4eeccd8105f25d227c50b6bed answers_sha256=1330aa8e59d9c6987b5fa0e0e29a0fe94252962946e0ede941a8d57d3e3e7037 unknown_commands=0
2026-12-03 15:43:27 UTC  DONE  all conditions hold
2026-12-03 15:59:59 UTC  DONE  all conditions hold
```
