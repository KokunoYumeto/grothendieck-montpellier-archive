# How the run worked: Q157x2_65_157-2_323

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_65_157-2_323

Page: cote 157-2, scan 323. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:24 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 15:28:52 UTC  CROP  P02 P02_c01.jpg scan_box=873,65,1336,209 size=700x218
2026-12-03 15:28:52 UTC  CROP  P06 P06_c01.jpg scan_box=930,593,1293,691 size=700x189
2026-12-03 15:28:53 UTC  CROP  P07 P07_c01.jpg scan_box=753,673,872,788 size=700x676
2026-12-03 15:28:53 UTC  CROP  P08 P08_c01.jpg scan_box=568,819,950,927 size=700x198
2026-12-03 15:28:54 UTC  CROP  P08 P08_c02.jpg scan_box=1271,787,1523,912 size=700x347
2026-12-03 15:28:54 UTC  CROP  P10 P10_c01.jpg scan_box=473,1244,535,1319 size=579x700
2026-12-03 15:28:55 UTC  CROP  P11 P11_c01.jpg scan_box=454,1559,515,1633 size=577x700
2026-12-03 15:28:55 UTC  CROP  P12 P12_c01.jpg scan_box=1194,1775,1438,1855 size=700x230
2026-12-03 15:28:55 UTC  CROP  P15 P15_c01.jpg scan_box=674,2206,779,2280 size=700x493
2026-12-03 15:28:56 UTC  CROP  X01 X01_c01.jpg scan_box=843,294,1010,375 size=700x340 on=G01
2026-12-03 15:31:01 UTC  READINGS  places=8 letters=8 seen_sha256=187bb73cb578424b5157f04b408863a130d90e5dc1997e7c8526cff6c952d63d
2026-12-03 15:34:33 UTC  APPLY  places=8 changed=7 page_sha256=8331522ea3e79eec6fd1a64b104018ea87ed2b3f566a9de84d059b366d243a77 answers_sha256=428407327ad9ae42422224465dd537877485631965e971a19f5d031ebb27c329 unknown_commands=0
2026-12-03 15:34:34 UTC  DONE  all conditions hold
```
