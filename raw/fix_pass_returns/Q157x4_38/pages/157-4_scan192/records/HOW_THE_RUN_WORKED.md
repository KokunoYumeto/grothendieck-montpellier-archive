# How the run worked: Q157x4_38_157-4_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_38_157-4_192

Page: cote 157-4, scan 192. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:14:57 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=28
2026-12-03 16:16:12 UTC  CROP  P01 P01_c01.jpg scan_box=1137,120,1336,200 size=700x281
2026-12-03 16:16:12 UTC  CROP  P02 P02_c01.jpg scan_box=1352,103,1662,197 size=700x212
2026-12-03 16:16:12 UTC  CROP  P04 P04_c01.jpg scan_box=641,328,720,384 size=700x496
2026-12-03 16:16:12 UTC  CROP  P13 P13_c01.jpg scan_box=528,1045,933,1165 size=700x207
2026-12-03 16:16:12 UTC  CROP  P15 P15_c01.jpg scan_box=262,1355,477,1425 size=700x228
2026-12-03 16:16:12 UTC  CROP  P17 P17_c01.jpg scan_box=1072,1635,1187,1702 size=700x408
2026-12-03 16:16:13 UTC  CROP  P25 P25_c01.jpg scan_box=518,2229,616,2306 size=700x550
2026-12-03 16:16:13 UTC  CROP  P27 P27_c01.jpg scan_box=1106,2158,1231,2250 size=700x515
2026-12-03 16:17:21 UTC  READINGS  places=8 letters=8 seen_sha256=bdb27e179c157def63a79bd0c3a6040d2d4979a0fbf5f29f7a692c16d484f7ea
2026-12-03 16:20:04 UTC  CROP  P02 P02_c02.jpg scan_box=1494,76,1666,170 size=700x383
2026-12-03 16:20:04 UTC  CROP  P27 P27_c02.jpg scan_box=1500,2153,1669,2265 size=700x464
2026-12-03 16:20:04 UTC  CROP  X01 X01_c01.jpg scan_box=241,372,392,459 size=700x403 on=G01
2026-12-03 16:20:04 UTC  CROP  X02 X02_c01.jpg scan_box=1406,355,1498,394 size=700x297 on=G01
2026-12-03 16:20:05 UTC  CROP  X03 X03_c01.jpg scan_box=1271,397,1629,481 size=700x164 on=G01
2026-12-03 16:20:05 UTC  CROP  X04 X04_c01.jpg scan_box=752,516,880,604 size=700x481 on=G01
2026-12-03 16:20:05 UTC  CROP  X05 X05_c01.jpg scan_box=959,590,1112,667 size=700x352 on=G01
2026-12-03 16:20:05 UTC  CROP  X06 X06_c01.jpg scan_box=1135,736,1300,818 size=700x348 on=G02
2026-12-03 16:20:05 UTC  CROP  X07 X07_c01.jpg scan_box=258,997,384,1092 size=700x528 on=G02
2026-12-03 16:20:06 UTC  CROP  X08 X08_c01.jpg scan_box=824,2145,901,2200 size=700x500 on=G04
2026-12-03 16:22:26 UTC  APPLY  places=8 changed=13 page_sha256=d530917313dab1394e9bf79580fb7854ccfb1a80764bc21a0bcf89bfb623a441 answers_sha256=7e5fa8f96dd850c3ed714748ba08a585da299dec7144c74867d89ff1a79a2b65 unknown_commands=0
2026-12-03 16:22:26 UTC  DONE  all conditions hold
2026-12-03 16:28:13 UTC  DONE  all conditions hold
```
