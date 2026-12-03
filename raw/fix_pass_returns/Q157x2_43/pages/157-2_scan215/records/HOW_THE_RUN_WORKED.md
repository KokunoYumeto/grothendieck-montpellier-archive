# How the run worked: Q157x2_43_157-2_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_43_157-2_215

Page: cote 157-2, scan 215. Written by tools/done.py from out/progress.log, 2026-12-03 16:13:26 UTC.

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
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:33 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=20
2026-12-03 15:47:42 UTC  CROP  P01 P01_c01.jpg scan_box=1355,111,1545,194 size=700x306
2026-12-03 15:47:42 UTC  CROP  P03 P03_c01.jpg scan_box=861,274,1129,363 size=700x232
2026-12-03 15:47:42 UTC  CROP  P09 P09_c01.jpg scan_box=625,1212,1130,1323 size=700x154
2026-12-03 15:47:42 UTC  CROP  P10 P10_c01.jpg scan_box=725,1297,1140,1436 size=700x234
2026-12-03 15:47:42 UTC  CROP  P10 P10_c02.jpg scan_box=1120,1244,1676,1381 size=700x172
2026-12-03 15:47:43 UTC  CROP  P13 P13_c01.jpg scan_box=1106,1610,1235,1702 size=700x499
2026-12-03 15:47:43 UTC  CROP  P16 P16_c01.jpg scan_box=521,1966,633,2073 size=700x669
2026-12-03 15:47:43 UTC  CROP  P19 P19_c01.jpg scan_box=1014,2188,1164,2286 size=700x457
2026-12-03 15:47:43 UTC  CROP  P21 P21_c01.jpg scan_box=15,2027,606,2342 size=700x373 on=page.jpg
2026-12-03 15:49:27 UTC  CROP  P21 P21_c02.jpg scan_box=183,2067,658,2310 size=700x358 on=page.jpg
2026-12-03 15:50:00 UTC  READINGS  places=9 letters=9 seen_sha256=655704789bc11818cb0aff1bfe513f1284aaeeef7678bdd481adf5cf8d60ec59
2026-12-03 15:51:39 UTC  CROP  P06 P06_c01.jpg scan_box=1173,429,1427,534 size=700x289
2026-12-03 15:52:54 UTC  APPLY  places=9 changed=9 page_sha256=d8aeb4cc333ff5d9db29662d23b8433a402a511fdba3ce161fec36ddd14c1721 answers_sha256=f6441a3565632845964b9e155de4033b721ee7e46293ce8ff781c3a6a699cd46 unknown_commands=0
2026-12-03 15:52:55 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:53:04 UTC  CROP  X01 X01_c01.jpg scan_box=1092,552,1211,610 size=700x341 on=G02
2026-12-03 15:53:13 UTC  APPLY  places=9 changed=9 page_sha256=d8aeb4cc333ff5d9db29662d23b8433a402a511fdba3ce161fec36ddd14c1721 answers_sha256=f6441a3565632845964b9e155de4033b721ee7e46293ce8ff781c3a6a699cd46 unknown_commands=0
2026-12-03 15:53:13 UTC  DONE  all conditions hold
2026-12-03 16:04:05 UTC  APPLY  places=9 changed=9 page_sha256=8af35b825f40b2221293dd4fd04253fe87d7daa6fdf89613dbe0565686a20c5b answers_sha256=e2d7b8e0fba7eac2ad0caee904ef564ad2fe802fbb2fbb78b0d7ac0f063abcd3 unknown_commands=0
2026-12-03 16:04:05 UTC  DONE  all conditions hold
2026-12-03 16:13:26 UTC  DONE  all conditions hold
```
