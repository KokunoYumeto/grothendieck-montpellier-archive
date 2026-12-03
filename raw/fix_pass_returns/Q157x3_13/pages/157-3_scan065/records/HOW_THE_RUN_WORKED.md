# How the run worked: Q157x3_13_157-3_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_13_157-3_065

Page: cote 157-3, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:33 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=22
2026-12-03 15:43:17 UTC  CROP  P01 P01_c01.jpg scan_box=241,82,348,152 size=700x458
2026-12-03 15:43:17 UTC  CROP  P02 P02_c01.jpg scan_box=433,76,772,153 size=700x159
2026-12-03 15:43:18 UTC  CROP  P06 P06_c01.jpg scan_box=1084,381,1418,469 size=700x184
2026-12-03 15:43:18 UTC  CROP  P08 P08_c01.jpg scan_box=802,438,966,507 size=700x295
2026-12-03 15:43:18 UTC  CROP  P09 P09_c01.jpg scan_box=571,516,830,705 size=700x511
2026-12-03 15:43:19 UTC  CROP  P09 P09_c02.jpg scan_box=637,672,766,1028 size=254x700
2026-12-03 15:43:19 UTC  CROP  P12 P12_c01.jpg scan_box=659,1218,873,1287 size=700x226
2026-12-03 15:43:19 UTC  CROP  P14 P14_c01.jpg scan_box=765,1613,908,1677 size=700x313
2026-12-03 15:43:19 UTC  CROP  P19 P19_c01.jpg scan_box=951,2091,1115,2143 size=700x222
2026-12-03 15:43:19 UTC  CROP  P20 P20_c01.jpg scan_box=492,2206,569,2264 size=700x527
2026-12-03 15:43:20 UTC  CROP  P21 P21_c01.jpg scan_box=1066,2139,1157,2214 size=700x577
2026-12-03 15:43:20 UTC  CROP  P25 P25_c01.jpg scan_box=19,601,491,1143 size=610x700 on=page.jpg
2026-12-03 15:43:20 UTC  CROP  P27 P27_c01.jpg scan_box=15,2071,503,2358 size=700x412 on=page.jpg
2026-12-03 15:44:53 UTC  CROP  P02 P02_c02.jpg scan_box=543,85,623,149 size=700x560
2026-12-03 15:45:40 UTC  READINGS  places=12 letters=12 seen_sha256=de63ae39334699e74acb8131fec1342508bfb35a5719a4ab3d7a3295c6aba1f4
2026-12-03 15:47:23 UTC  CROP  X01 X01_c01.jpg scan_box=935,1911,1063,1996 size=700x465 on=G04
2026-12-03 15:49:04 UTC  APPLY  places=12 changed=8 page_sha256=9181e905a0b033150419c0890fab6b109c3b38c457cf9cec51aee6b402cdb756 answers_sha256=48742b70821f5c9736df005ee0ab64fdb71973784e7faec9ce584f67f1469288 unknown_commands=0
2026-12-03 15:49:04 UTC  DONE  all conditions hold
2026-12-03 16:03:13 UTC  DONE  all conditions hold
```
