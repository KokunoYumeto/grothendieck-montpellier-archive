# How the run worked: Q157x2_45_157-2_224

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_45_157-2_224

Page: cote 157-2, scan 224. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:14:00 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=13
2026-12-03 18:15:14 UTC  CROP  P01 P01_c01.jpg scan_box=918,92,1163,168 size=700x217
2026-12-03 18:15:14 UTC  CROP  P03 P03_c01.jpg scan_box=499,302,580,371 size=700x596
2026-12-03 18:15:14 UTC  CROP  P06 P06_c01.jpg scan_box=502,839,589,933 size=648x700
2026-12-03 18:15:14 UTC  CROP  P06 P06_c02.jpg scan_box=1362,755,1545,853 size=700x375
2026-12-03 18:15:14 UTC  CROP  X01 X01_c01.jpg scan_box=274,1196,463,1388 size=689x700 on=G03
2026-12-03 18:15:48 UTC  CROP  X01 X01_c02.jpg scan_box=735,1212,912,1397 size=670x700 on=G03
2026-12-03 18:15:49 UTC  READINGS  places=3 letters=3 seen_sha256=51639ac83b7735a7dca8f509929e8b8f812d7b0f141211ff61c333485c0e2e8a
2026-12-03 18:16:46 UTC  CROP  X02 X02_c01.jpg scan_box=1406,201,1487,234 size=700x285 on=G01
2026-12-03 18:16:46 UTC  CROP  X03 X03_c01.jpg scan_box=1129,1162,1211,1220 size=700x495 on=G03
2026-12-03 18:16:46 UTC  CROP  X04 X04_c01.jpg scan_box=431,1790,524,1861 size=700x534 on=G04
2026-12-03 18:17:29 UTC  APPLY  places=3 changed=7 page_sha256=350596fb19898d913105324be3bf790a2717a2428d2b160f4cb798ea79d95324 answers_sha256=d6580fb22fd4c30f4e8b2a4b7507e92da3d46e31561aec73054d15b2d4e2d870 unknown_commands=0
2026-12-03 18:17:29 UTC  DONE  all conditions hold
```
