# How the run worked: Q156x6_09_156-6_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_09_156-6_074

Page: cote 156-6, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:07:44 UTC  PLACES  places=12 pictures=5 his=7 placed_by_map=20
2026-12-03 14:08:43 UTC  CROP  P01 P01_c01.jpg scan_box=753,117,1047,225 size=700x257
2026-12-03 14:08:44 UTC  CROP  P04 P04_c01.jpg scan_box=1046,302,1188,398 size=700x473
2026-12-03 14:08:44 UTC  CROP  P05 P05_c01.jpg scan_box=419,405,569,493 size=700x411
2026-12-03 14:08:44 UTC  CROP  P08 P08_c01.jpg scan_box=618,491,817,569 size=700x274
2026-12-03 14:08:44 UTC  CROP  P09 P09_c01.jpg scan_box=240,589,677,682 size=700x149
2026-12-03 14:08:44 UTC  CROP  P14 P14_c01.jpg scan_box=1074,752,1440,836 size=700x161
2026-12-03 14:08:45 UTC  CROP  P15 P15_c01.jpg scan_box=505,875,717,979 size=700x343
2026-12-03 14:08:45 UTC  CROP  P16 P16_c01.jpg scan_box=217,1069,771,1235 size=700x210
2026-12-03 14:08:45 UTC  CROP  P17 P17_c01.jpg scan_box=413,1389,864,1814 size=700x660
2026-12-03 14:08:45 UTC  CROP  P18 P18_c01.jpg scan_box=975,1654,1641,1800 size=700x153
2026-12-03 14:08:45 UTC  CROP  P19 P19_c01.jpg scan_box=548,1991,1041,2081 size=700x128
2026-12-03 14:08:45 UTC  CROP  P20 P20_c01.jpg scan_box=1218,2163,1457,2263 size=700x293
2026-12-03 14:09:29 UTC  CROP  P16 P16_c02.jpg scan_box=625,946,1257,1105 size=700x176
2026-12-03 14:09:29 UTC  CROP  P19 P19_c02.jpg scan_box=603,2069,1056,2146 size=700x119
2026-12-03 14:10:08 UTC  READINGS  places=12 letters=22 seen_sha256=a295ae0f34c1a07fb21927d83251a71744129ca3e390819c249222b3fcb77214
2026-12-03 14:11:06 UTC  CROP  P16 P16_c03.jpg scan_box=1523,1305,1674,1402 size=700x450
2026-12-03 14:13:08 UTC  APPLY  places=12 changed=10 page_sha256=6b4c7da4734a32b85108ba4295ce1dc4c2676de0761960154f096d76703d9b1f answers_sha256=28b544339836fbe0b88b0dd347139375c93c9dbac53572e1212634dddb01a06f unknown_commands=0
2026-12-03 14:13:08 UTC  DONE  all conditions hold
```
