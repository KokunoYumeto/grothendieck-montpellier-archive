# How the run worked: Q32_05_32_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_05_32_033

Page: cote 32, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:50 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=7
2026-12-03 18:13:15 UTC  CROP  P02 P02_c01.jpg scan_box=1003,160,1155,245 size=700x391
2026-12-03 18:13:15 UTC  CROP  P02 P02_c02.jpg scan_box=605,242,812,368 size=700x426 on=G02
2026-12-03 18:13:15 UTC  CROP  P03 P03_c01.jpg scan_box=1117,729,1266,825 size=700x451 on=G04
2026-12-03 18:13:15 UTC  CROP  P04 P04_c01.jpg scan_box=276,591,396,662 size=700x414
2026-12-03 18:13:15 UTC  CROP  P05 P05_c01.jpg scan_box=143,459,498,540 size=700x160
2026-12-03 18:13:15 UTC  CROP  P05 P05_c02.jpg scan_box=14,446,273,531 size=700x230 on=page.jpg
2026-12-03 18:13:15 UTC  CROP  P06 P06_c01.jpg scan_box=930,346,1326,458 size=700x198 on=G03
2026-12-03 18:13:16 UTC  CROP  P06 P06_c02.jpg scan_box=244,383,502,474 size=700x247 on=G03
2026-12-03 18:13:16 UTC  CROP  P07 P07_c01.jpg scan_box=1195,158,1465,259 size=700x262 on=G01
2026-12-03 18:13:16 UTC  CROP  P07 P07_c02.jpg scan_box=1259,339,1630,459 size=700x226 on=G02
2026-12-03 18:13:16 UTC  CROP  X01 X01_c01.jpg scan_box=346,72,811,157 size=700x128 on=G01
2026-12-03 18:13:16 UTC  CROP  X02 X02_c01.jpg scan_box=1173,32,1549,126 size=700x175 on=G01
2026-12-03 18:13:43 UTC  CROP  P07 P07_c03.jpg scan_box=1363,68,1653,328 size=700x628 on=G01
2026-12-03 18:13:43 UTC  CROP  P06 P06_c03.jpg scan_box=1237,317,1280,357 size=700x651 on=G02
2026-12-03 18:14:07 UTC  READINGS  places=6 letters=12 seen_sha256=6d7f559c2c269f94891d610e281621789ac4f3451e9ccaedae18224e01931e3d
2026-12-03 18:15:57 UTC  APPLY  places=6 changed=3 page_sha256=290312837d37f5b0bdaf912bf1604cc1fdba5399612e3fed49e7fac9fc48c522 answers_sha256=6b42f73762213579095f196d42ecce0b043e1b2507394dd6169cd2b9ce44d759 unknown_commands=0
2026-12-03 18:15:57 UTC  DONE  all conditions hold
```
