# How the run worked: Q157x4_29_157-4_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_29_157-4_145

Page: cote 157-4, scan 145. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P28 (none (G04 x0.59)).

## The log

```
2026-12-03 15:22:14 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=38
2026-12-03 15:24:05 UTC  CROP  P01 P01_c01.jpg scan_box=1346,109,1495,177 size=700x319
2026-12-03 15:24:05 UTC  CROP  P13 P13_c01.jpg scan_box=687,753,922,830 size=700x229
2026-12-03 15:24:05 UTC  CROP  P14 P14_c01.jpg scan_box=1390,883,1576,953 size=700x263
2026-12-03 15:24:06 UTC  CROP  P14 P14_c02.jpg scan_box=640,833,856,1026 size=700x625
2026-12-03 15:24:06 UTC  CROP  P15 P15_c01.jpg scan_box=879,1015,1099,1090 size=700x239 on=G03
2026-12-03 15:24:06 UTC  CROP  P18 P18_c01.jpg scan_box=292,1133,365,1201 size=700x652
2026-12-03 15:24:06 UTC  CROP  P19 P19_c01.jpg scan_box=234,1151,606,1327 size=700x331
2026-12-03 15:24:07 UTC  CROP  P19 P19_c02.jpg scan_box=953,1081,1663,1289 size=700x205
2026-12-03 15:24:07 UTC  CROP  P23 P23_c01.jpg scan_box=915,1448,1457,1541 size=700x120
2026-12-03 15:24:07 UTC  CROP  P27 P27_c01.jpg scan_box=254,1776,492,1924 size=700x435
2026-12-03 15:24:07 UTC  CROP  P30 P30_c01.jpg scan_box=1492,1890,1674,1965 size=700x288
2026-12-03 15:24:08 UTC  CROP  P32 P32_c01.jpg scan_box=800,1997,1033,2090 size=700x279
2026-12-03 15:24:08 UTC  CROP  P34 P34_c01.jpg scan_box=1036,2070,1330,2158 size=700x210
2026-12-03 15:24:08 UTC  CROP  P38 P38_c01.jpg scan_box=693,2132,1335,2244 size=700x122
2026-12-03 15:24:08 UTC  CROP  P39 P39_c01.jpg scan_box=19,375,231,610 size=631x700 on=page.jpg
2026-12-03 15:24:09 UTC  CROP  P40 P40_c01.jpg scan_box=3,622,279,993 size=521x700 on=page.jpg
2026-12-03 15:24:09 UTC  CROP  P41 P41_c01.jpg scan_box=962,634,1669,832 size=700x196 on=G02
2026-12-03 15:24:09 UTC  CROP  X01 X01_c01.jpg scan_box=653,1688,853,1777 size=700x312 on=G04
2026-12-03 15:26:14 UTC  READINGS  places=16 letters=16 seen_sha256=85908a0572bf36a88e85ac1fae7d3b1a0bf02bb65992f8dd80554448cfb677de
2026-12-03 15:28:33 UTC  CROP  P13 P13_c02.jpg scan_box=502,764,625,836 size=700x410
2026-12-03 15:28:33 UTC  CROP  X02 X02_c01.jpg scan_box=770,2183,962,2292 size=700x397 on=G04
2026-12-03 15:28:33 UTC  CROP  P20 P20_c01.jpg scan_box=956,1367,1147,1446 size=700x290 on=G03
2026-12-03 15:30:40 UTC  APPLY-STOPPED  row P15: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is 'r,s\ge\mathrm{Sup}(\pi_1,\deleted{\illegible{1}}C_1)'.
2026-12-03 15:30:46 UTC  APPLY  places=16 changed=16 page_sha256=c0387a7a09c80b4fccec0b81a720e4b7f4ab5cbf6ff18212d45e9381c57abb9b answers_sha256=36d6582879aff3136fc11651920973ceaaf526641461382389a472110ea33655 unknown_commands=1
2026-12-03 15:30:46 UTC  DONE  all conditions hold
2026-12-03 15:31:00 UTC  APPLY  places=16 changed=16 page_sha256=7ac17347db0f11c8f82bb0cbc72727d24c669d2aee63de85c75b34d1d2a2e7ea answers_sha256=ff7778fc4437f76574eb2c772d43b08667e7f4d3de2d9f66257659580ddc7f34 unknown_commands=0
2026-12-03 15:31:00 UTC  DONE  all conditions hold
```
