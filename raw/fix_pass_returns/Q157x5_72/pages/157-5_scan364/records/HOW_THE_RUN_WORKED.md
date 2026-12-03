# How the run worked: Q157x5_72_157-5_364

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_72_157-5_364

Page: cote 157-5, scan 364. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:30:54 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=15
2026-12-03 18:32:02 UTC  CROP  P02 P02_c01.jpg scan_box=238,199,369,332 size=689x700
2026-12-03 18:32:04 UTC  CROP  P04 P04_c01.jpg scan_box=999,152,1118,213 size=700x359
2026-12-03 18:32:06 UTC  CROP  P04 P04_c02.jpg scan_box=1410,132,1591,209 size=700x298
2026-12-03 18:32:07 UTC  CROP  P05 P05_c01.jpg scan_box=1101,287,1255,456 size=638x700
2026-12-03 18:32:07 UTC  CROP  P05 P05_c02.jpg scan_box=1279,287,1369,367 size=700x622
2026-12-03 18:32:07 UTC  CROP  P08 P08_c01.jpg scan_box=246,601,362,690 size=700x537
2026-12-03 18:32:07 UTC  CROP  P10 P10_c01.jpg scan_box=1349,514,1622,613 size=700x254
2026-12-03 18:32:08 UTC  CROP  P12 P12_c01.jpg scan_box=1503,606,1638,715 size=700x565
2026-12-03 18:32:08 UTC  CROP  P13 P13_c01.jpg scan_box=1212,764,1349,846 size=700x419
2026-12-03 18:32:08 UTC  CROP  X01 X01_c01.jpg scan_box=890,786,1014,856 size=700x395 on=G02
2026-12-03 18:33:15 UTC  READINGS  places=7 letters=7 seen_sha256=521bed6cb17b1ce611d2494b2cc9d78dde074508e8e93cadd524954cc4eee65a
2026-12-03 18:35:24 UTC  READINGS  places=7 letters=7 seen_sha256=2bda65eddbb887057e9a3da12a8e98186614328f65ae9ec9adc3fdeecc642620
2026-12-03 18:36:27 UTC  APPLY  places=7 changed=8 page_sha256=1f27d3425567e9691e6e8ac7fd4033fd21b0c23fe7f130e63af1bd17bd000c53 answers_sha256=49da7f3543e16df971b0c0ebf440dbd59c22bbf2f1972ccae430e030cffb6c38 unknown_commands=0
2026-12-03 18:36:28 UTC  DONE  all conditions hold
2026-12-03 18:36:58 UTC  DONE  all conditions hold
```
