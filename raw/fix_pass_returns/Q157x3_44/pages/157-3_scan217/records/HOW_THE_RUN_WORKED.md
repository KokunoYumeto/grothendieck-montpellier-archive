# How the run worked: Q157x3_44_157-3_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_44_157-3_217

Page: cote 157-3, scan 217. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:22:22 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=21
2026-12-03 18:23:07 UTC  CROP  P01 P01_c01.jpg scan_box=441,90,596,172 size=700x370
2026-12-03 18:23:08 UTC  CROP  P03 P03_c01.jpg scan_box=1217,529,1353,607 size=700x401
2026-12-03 18:23:08 UTC  CROP  P05 P05_c01.jpg scan_box=592,688,795,804 size=700x400
2026-12-03 18:23:08 UTC  CROP  P08 P08_c01.jpg scan_box=1012,848,1282,945 size=700x251
2026-12-03 18:23:08 UTC  CROP  P09 P09_c01.jpg scan_box=1267,971,1369,1073 size=700x700
2026-12-03 18:23:09 UTC  CROP  P16 P16_c01.jpg scan_box=757,1534,1022,1652 size=700x312
2026-12-03 18:23:09 UTC  CROP  P18 P18_c01.jpg scan_box=315,1841,413,1940 size=693x700
2026-12-03 18:23:09 UTC  CROP  P21 P21_c01.jpg scan_box=1452,2176,1569,2269 size=700x556
2026-12-03 18:24:05 UTC  READINGS  places=8 letters=8 seen_sha256=66fd70a2bef24946d67fc144dde7c1ebf2079d34bb313331b4e5846c67973c0d
2026-12-03 18:24:51 UTC  CROP  X01 X01_c01.jpg scan_box=1468,86,1566,157 size=700x507 on=G01
2026-12-03 18:24:51 UTC  CROP  P06 P06_c01.jpg scan_box=1040,740,1442,869 size=700x225 on=G02
2026-12-03 18:24:52 UTC  CROP  P13 P13_c01.jpg scan_box=1366,1153,1575,1273 size=700x402 on=G03
2026-12-03 18:26:04 UTC  APPLY  places=8 changed=6 page_sha256=20035b593f2d20189969aefebb9482a24513d1511b19131598db3490dc5a72a4 answers_sha256=a05a0b0f2262d92b4575036fbdc18bab5ce9a1a7b0e2273342a22ff66dff9059 unknown_commands=0
2026-12-03 18:26:04 UTC  DONE  all conditions hold
```
