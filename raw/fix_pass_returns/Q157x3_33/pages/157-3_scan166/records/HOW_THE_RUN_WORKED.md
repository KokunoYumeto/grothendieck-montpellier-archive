# How the run worked: Q157x3_33_157-3_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_33_157-3_166

Page: cote 157-3, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:48 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=21
2026-12-03 15:43:01 UTC  CROP  P01 P01_c01.jpg scan_box=731,111,1060,184 size=700x155
2026-12-03 15:43:01 UTC  CROP  P04 P04_c01.jpg scan_box=1180,448,1245,529 size=562x700
2026-12-03 15:43:01 UTC  CROP  P07 P07_c01.jpg scan_box=728,662,1007,751 size=700x223
2026-12-03 15:43:01 UTC  CROP  P09 P09_c01.jpg scan_box=462,888,529,942 size=700x564
2026-12-03 15:43:02 UTC  CROP  P10 P10_c01.jpg scan_box=555,955,650,1024 size=700x508
2026-12-03 15:43:02 UTC  CROP  P12 P12_c01.jpg scan_box=1451,877,1653,956 size=700x274
2026-12-03 15:43:02 UTC  CROP  P13 P13_c01.jpg scan_box=751,1206,839,1298 size=670x700
2026-12-03 15:43:02 UTC  CROP  P16 P16_c01.jpg scan_box=545,1365,941,1462 size=700x171
2026-12-03 15:43:03 UTC  CROP  P21 P21_c01.jpg scan_box=1171,2227,1273,2290 size=700x432
2026-12-03 15:43:03 UTC  CROP  X01 X01_c01.jpg scan_box=837,1211,1009,1286 size=700x305 on=G03
2026-12-03 15:43:03 UTC  CROP  X02 X02_c01.jpg scan_box=821,2169,1113,2243 size=700x177 on=G05
2026-12-03 15:44:39 UTC  READINGS  places=9 letters=9 seen_sha256=7292ff6f7c068736f712fe4400a66acf7707940a59aad4bcf1e50328488c9fa9
2026-12-03 15:46:44 UTC  APPLY  places=9 changed=9 page_sha256=3b1c5f29a066b71e6494514548b9e41bea4b9aacd67eecf732c1787e3978c72a answers_sha256=6560e7b9ed918b84597f1b1a76950e2b866153368b3686a24d05a0617d021274 unknown_commands=0
2026-12-03 15:46:44 UTC  DONE  all conditions hold
2026-12-03 15:47:29 UTC  DONE  all conditions hold
```
