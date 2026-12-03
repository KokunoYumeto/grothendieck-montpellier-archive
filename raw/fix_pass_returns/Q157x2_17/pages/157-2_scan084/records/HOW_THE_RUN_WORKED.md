# How the run worked: Q157x2_17_157-2_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_17_157-2_084

Page: cote 157-2, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:24 UTC.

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
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:41 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-03 15:39:40 UTC  CROP  P01 P01_c01.jpg scan_box=507,384,917,510 size=700x215
2026-12-03 15:39:41 UTC  CROP  P01 P01_c02.jpg scan_box=927,339,1515,503 size=700x195
2026-12-03 15:39:41 UTC  CROP  P02 P02_c01.jpg scan_box=405,742,532,864 size=700x672
2026-12-03 15:39:41 UTC  CROP  P05 P05_c01.jpg scan_box=1087,1053,1354,1163 size=700x288
2026-12-03 15:39:41 UTC  CROP  P06 P06_c01.jpg scan_box=466,1194,629,1309 size=700x494
2026-12-03 15:39:42 UTC  CROP  P07 P07_c01.jpg scan_box=794,1261,992,1347 size=700x304
2026-12-03 15:39:42 UTC  CROP  P10 P10_c01.jpg scan_box=941,1652,1095,1740 size=700x400
2026-12-03 15:39:42 UTC  CROP  P11 P11_c01.jpg scan_box=907,1922,1563,2062 size=700x149
2026-12-03 15:39:42 UTC  CROP  P12 P12_c01.jpg scan_box=670,2184,1031,2314 size=700x252
2026-12-03 15:39:43 UTC  CROP  P13 P13_c01.jpg scan_box=955,2274,1073,2318 size=700x261
2026-12-03 15:39:43 UTC  CROP  P14 P14_c01.jpg scan_box=991,2303,1070,2346 size=700x381
2026-12-03 15:39:43 UTC  CROP  P15 P15_c01.jpg scan_box=1289,2286,1407,2342 size=700x332
2026-12-03 15:40:55 UTC  READINGS  places=11 letters=11 seen_sha256=c2f2757d86a549931a14ff4c0972c31f8cc2708a166cfb44e39646259ffbe7f9
2026-12-03 15:42:14 UTC  CROP  P15 P15_c02.jpg scan_box=1246,2282,1412,2345 size=700x266
2026-12-03 15:43:04 UTC  APPLY  places=11 changed=8 page_sha256=ee3968e43145cbb8ad60d2671b3bda42b84d7434d97a823c7411945ab1f0a110 answers_sha256=9e67bc3f2d58762ba61e72c22fb127fb7633685a28d74574d7fc6b3fdfb54d86 unknown_commands=0
2026-12-03 15:43:04 UTC  DONE  all conditions hold
2026-12-03 16:01:24 UTC  DONE  all conditions hold
```
