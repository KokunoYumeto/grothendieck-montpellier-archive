# How the run worked: Q157x4_12_157-4_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_12_157-4_059

Page: cote 157-4, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:09 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=16
2026-12-03 15:54:19 UTC  CROP  P01 P01_c01.jpg scan_box=693,152,823,246 size=700x506
2026-12-03 15:54:19 UTC  CROP  P01 P01_c02.jpg scan_box=719,215,1198,341 size=700x184
2026-12-03 15:54:19 UTC  CROP  P03 P03_c01.jpg scan_box=749,598,917,692 size=700x392
2026-12-03 15:54:20 UTC  CROP  P05 P05_c01.jpg scan_box=613,746,884,838 size=700x238
2026-12-03 15:54:20 UTC  CROP  P06 P06_c01.jpg scan_box=1184,661,1448,760 size=700x262
2026-12-03 15:54:20 UTC  CROP  P10 P10_c01.jpg scan_box=800,1362,959,1486 size=700x546
2026-12-03 15:54:20 UTC  CROP  P13 P13_c01.jpg scan_box=1286,1473,1641,1612 size=700x274
2026-12-03 15:54:20 UTC  CROP  P14 P14_c01.jpg scan_box=579,1612,965,1760 size=700x268
2026-12-03 15:54:20 UTC  CROP  P16 P16_c01.jpg scan_box=620,1823,811,1936 size=700x414
2026-12-03 15:55:37 UTC  READINGS  places=8 letters=8 seen_sha256=cdbcc5b4b44cd87129bdfcf0b05881076861b472d469de5d2cc2a7ab72d8b64a
2026-12-03 15:57:14 UTC  CROP  P14 P14_c02.jpg scan_box=781,1613,925,1753 size=700x681
2026-12-03 15:57:15 UTC  CROP  P03 P03_c02.jpg scan_box=371,933,596,1053 size=700x373 on=G02
2026-12-03 15:57:15 UTC  CROP  X01 X01_c01.jpg scan_box=524,489,1003,642 size=700x224 on=G01
2026-12-03 15:57:15 UTC  CROP  X02 X02_c01.jpg scan_box=1199,743,1641,850 size=700x169 on=G02
2026-12-03 15:57:15 UTC  CROP  X03 X03_c01.jpg scan_box=453,1329,599,1425 size=700x460 on=G02
2026-12-03 15:57:15 UTC  CROP  X04 X04_c01.jpg scan_box=1253,1763,1388,1874 size=700x576 on=G02
2026-12-03 15:59:00 UTC  APPLY  places=8 changed=10 page_sha256=cce240673c61ff2efc0bb28e9c795636f1d0337117b38f0187f1c58545b3f436 answers_sha256=b3acc996d7f85e8b2bb9263b3c1033069af918c4f274e68ec04ad8749a26005c unknown_commands=0
2026-12-03 15:59:00 UTC  DONE  all conditions hold
```
