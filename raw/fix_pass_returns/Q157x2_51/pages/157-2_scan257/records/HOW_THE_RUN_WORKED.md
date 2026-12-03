# How the run worked: Q157x2_51_157-2_257

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_51_157-2_257

Page: cote 157-2, scan 257. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:47 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-03 15:42:58 UTC  CROP  P01 P01_c01.jpg scan_box=1115,130,1314,217 size=700x306
2026-12-03 15:42:59 UTC  CROP  P01 P01_c02.jpg scan_box=906,397,983,502 size=513x700
2026-12-03 15:42:59 UTC  CROP  P01 P01_c03.jpg scan_box=578,241,661,313 size=700x607
2026-12-03 15:42:59 UTC  CROP  P05 P05_c01.jpg scan_box=695,1065,1082,1179 size=700x206
2026-12-03 15:42:59 UTC  CROP  P08 P08_c01.jpg scan_box=1015,1380,1124,1425 size=700x289
2026-12-03 15:43:00 UTC  CROP  P10 P10_c01.jpg scan_box=751,1727,852,1809 size=700x568
2026-12-03 15:43:00 UTC  CROP  P12 P12_c01.jpg scan_box=657,2032,1158,2125 size=700x130
2026-12-03 15:43:00 UTC  CROP  P15 P15_c01.jpg scan_box=577,2229,784,2302 size=700x247
2026-12-03 15:43:00 UTC  CROP  P17 P17_c01.jpg scan_box=15,1417,233,1577 size=700x514
2026-12-03 15:43:00 UTC  CROP  P17 P17_c02.jpg scan_box=17,1562,174,1672 size=700x490
2026-12-03 15:43:55 UTC  READINGS  places=7 letters=7 seen_sha256=4b4b6d3e732f8e22476814548fb770bfedd20e86fe40b90b50f7eb861b20464f
2026-12-03 15:47:47 UTC  CROP  X01 X01_c01.jpg scan_box=1345,862,1497,941 size=700x364 on=G02
2026-12-03 15:48:01 UTC  CROP  X02 X02_c01.jpg scan_box=631,1202,867,1293 size=700x270 on=G03
2026-12-03 15:49:58 UTC  APPLY  places=7 changed=8 page_sha256=4d40883a22b6e8ee103d0e359e4f986a284470b7b7f106b690cc5681c388c9ba answers_sha256=220441c0c4a3aec23764a1fb40e3220856cf60a6b6878603bcd0a20e2bf13707 unknown_commands=0
2026-12-03 15:49:58 UTC  DONE  all conditions hold
2026-12-03 15:51:48 UTC  APPLY  places=7 changed=8 page_sha256=1a8ab924efc29a11f5c103902556277e43d0a4e8b2be4b6630d26aa06699d56a answers_sha256=ed126bed59bc5ab1010948191967716067f138e540f4a84a708456db0ea191e4 unknown_commands=0
2026-12-03 15:51:48 UTC  DONE  all conditions hold
2026-12-03 16:04:17 UTC  DONE  all conditions hold
```
