# How the run worked: Q157x1_18_157-1_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_18_157-1_088

Page: cote 157-1, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:36:53 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=16
2026-12-03 18:37:29 UTC  CROP  P01 P01_c01.jpg scan_box=1046,3,1654,100 size=700x112 on=page.jpg
2026-12-03 18:37:29 UTC  CROP  P02 P02_c01.jpg scan_box=628,530,682,584 size=700x700
2026-12-03 18:37:29 UTC  CROP  P03 P03_c01.jpg scan_box=631,571,908,733 size=700x409
2026-12-03 18:37:29 UTC  CROP  P03 P03_c02.jpg scan_box=1468,538,1666,621 size=700x293
2026-12-03 18:37:29 UTC  CROP  P03 P03_c03.jpg scan_box=665,781,893,868 size=700x267
2026-12-03 18:37:29 UTC  CROP  P07 P07_c01.jpg scan_box=1232,1238,1462,1315 size=700x234
2026-12-03 18:37:29 UTC  CROP  P17 P17_c01.jpg scan_box=745,1938,881,2018 size=700x412
2026-12-03 18:37:30 UTC  CROP  P18 P18_c01.jpg scan_box=951,1867,1153,1989 size=700x423
2026-12-03 18:37:30 UTC  CROP  P18 P18_c02.jpg scan_box=951,1982,1153,2091 size=700x378
2026-12-03 18:38:05 UTC  READINGS  places=6 letters=6 seen_sha256=5e63bc64c33d1ff5d2d3c5f03f8a9289948327820f89d1a52757290f807db901
2026-12-03 18:38:45 UTC  CROP  P18 P18_c03.jpg scan_box=1317,1911,1409,1993 size=700x624
2026-12-03 18:39:38 UTC  APPLY  places=6 changed=3 page_sha256=a52273e27574dd8d2fe5caf581ae2d11f921be0ac7a29f9b3444c337bf4d96dd answers_sha256=78c64f9647c77eacc20efdd10547659f2441c0339d15634ae04e4dc1dd272313 unknown_commands=0
2026-12-03 18:39:38 UTC  DONE  all conditions hold
```
