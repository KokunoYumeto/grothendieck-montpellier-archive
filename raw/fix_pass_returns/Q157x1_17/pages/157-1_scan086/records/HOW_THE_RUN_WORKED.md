# How the run worked: Q157x1_17_157-1_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_17_157-1_086

Page: cote 157-1, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:14 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=9
2026-12-03 15:45:35 UTC  CROP  P01 P01_c01.jpg scan_box=691,157,858,252 size=700x398
2026-12-03 15:45:35 UTC  CROP  P01 P01_c02.jpg scan_box=983,149,1361,249 size=700x185
2026-12-03 15:45:36 UTC  CROP  P06 P06_c01.jpg scan_box=440,1145,585,1232 size=700x420
2026-12-03 15:45:36 UTC  CROP  P07 P07_c01.jpg scan_box=726,1458,1068,1564 size=700x217
2026-12-03 15:46:11 UTC  CROP  P01 P01_c03.jpg scan_box=1269,162,1353,228 size=700x550
2026-12-03 15:46:28 UTC  READINGS  places=3 letters=3 seen_sha256=64ebae72141fac99fc0e567bf9306eefeb4d1b46e54da496230828955360fdc0
2026-12-03 15:47:14 UTC  CROP  X01 X01_c01.jpg scan_box=612,2000,705,2085 size=700x640 on=G05
2026-12-03 15:49:26 UTC  APPLY  places=3 changed=3 page_sha256=97ca670765eb2ba0a7c9d56ac06f213835117c57e6599b3ae2dac310be356e7d answers_sha256=5412c79bc2987aa57a009a30eb009fa74b0d3d284b22bba42b08f3d6f346cd8f unknown_commands=0
2026-12-03 15:49:26 UTC  DONE  all conditions hold
2026-12-03 15:55:10 UTC  DONE  all conditions hold
2026-12-03 15:56:19 UTC  DONE  all conditions hold
2026-12-03 15:57:35 UTC  DONE  all conditions hold
```
