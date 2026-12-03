# How the run worked: Q157x3_70_157-3_349

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_70_157-3_349

Page: cote 157-3, scan 349. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:09:22 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=19
2026-12-03 20:09:32 UTC  CROP  P05 P05_c01.jpg scan_box=1023,380,1254,500 size=700x364
2026-12-03 20:09:32 UTC  CROP  P06 P06_c01.jpg scan_box=1056,486,1249,582 size=700x348
2026-12-03 20:09:32 UTC  CROP  P09 P09_c01.jpg scan_box=1070,598,1391,807 size=700x456
2026-12-03 20:09:33 UTC  CROP  P11 P11_c01.jpg scan_box=751,775,1385,861 size=700x95
2026-12-03 20:09:33 UTC  CROP  P11 P11_c02.jpg scan_box=1495,673,1659,756 size=700x354
2026-12-03 20:09:33 UTC  CROP  P13 P13_c01.jpg scan_box=365,1330,557,1431 size=700x368
2026-12-03 20:09:33 UTC  CROP  P14 P14_c01.jpg scan_box=579,1400,818,1482 size=700x240
2026-12-03 20:09:33 UTC  CROP  P15 P15_c01.jpg scan_box=1098,1437,1433,1549 size=700x234
2026-12-03 20:09:33 UTC  CROP  P16 P16_c01.jpg scan_box=572,1536,903,1638 size=700x216
2026-12-03 20:09:33 UTC  CROP  P18 P18_c01.jpg scan_box=388,1973,606,2063 size=700x289
2026-12-03 20:09:48 UTC  READINGS  places=9 letters=9 seen_sha256=155c915a9eba4992271782f4e08aff2792441097ceacbc2c7fde82c36ed2f93b
2026-12-03 20:09:53 UTC  CROP  X01 X01_c01.jpg scan_box=439,2055,741,2148 size=700x216 on=G05
2026-12-03 20:09:53 UTC  CROP  X02 X02_c01.jpg scan_box=1049,2002,1299,2088 size=700x241 on=G05
2026-12-03 20:10:20 UTC  APPLY  places=9 changed=8 page_sha256=1ef73bc519ad62a3311eec100e60fe2991ed407a614f3359b145683421e5edb8 answers_sha256=c065f5d30cf06d5409435972916ab079a640788802ab348fc922a986fbc18939 unknown_commands=0
2026-12-03 20:10:20 UTC  DONE  all conditions hold
2026-12-03 20:15:28 UTC  DONE  all conditions hold
```
