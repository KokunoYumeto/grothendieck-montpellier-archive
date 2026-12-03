# How the run worked: Q157x4_41_157-4_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_41_157-4_208

Page: cote 157-4, scan 208. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:44:06 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=32
2026-12-03 20:44:16 UTC  CROP  P01 P01_c01.jpg scan_box=1358,86,1472,165 size=700x485
2026-12-03 20:44:16 UTC  CROP  P07 P07_c01.jpg scan_box=287,435,569,545 size=700x273 on=G01
2026-12-03 20:44:16 UTC  CROP  P09 P09_c01.jpg scan_box=269,538,516,636 size=700x278
2026-12-03 20:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=1077,579,1255,675 size=700x378
2026-12-03 20:44:16 UTC  CROP  P27 P27_c01.jpg scan_box=529,2007,770,2107 size=700x290
2026-12-03 20:44:17 UTC  CROP  P28 P28_c01.jpg scan_box=804,2036,1181,2134 size=700x182
2026-12-03 20:44:17 UTC  CROP  P30 P30_c01.jpg scan_box=435,2120,872,2243 size=700x197
2026-12-03 20:44:17 UTC  CROP  X01 X01_c01.jpg scan_box=805,1451,1125,1547 size=700x210 on=G04
2026-12-03 20:44:17 UTC  CROP  X02 X02_c01.jpg scan_box=320,636,479,743 size=700x471 on=G02
2026-12-03 20:44:30 UTC  READINGS  places=7 letters=7 seen_sha256=b8e67cd92e1be0c574b7fcedab1155700b2327c8e037321d4488366f5cf43f38
2026-12-03 20:44:43 UTC  CROP  X03 X03_c01.jpg scan_box=1001,1725,1342,1834 size=700x224 on=G05
2026-12-03 20:44:43 UTC  CROP  X04 X04_c01.jpg scan_box=297,2097,583,2205 size=700x264 on=G05
2026-12-03 20:44:44 UTC  CROP  P31 P31_c01.jpg scan_box=1274,2066,1529,2170 size=700x285 on=G05
2026-12-03 20:44:51 UTC  CROP  P24 P24_c01.jpg scan_box=786,1582,1291,1700 size=700x164 on=G05
2026-12-03 20:45:22 UTC  APPLY  places=7 changed=6 page_sha256=121f104adbff89b6623221acec3217d34602ebe68db54bca9506ee30d55585a5 answers_sha256=ee4af75fc0191055418278bbae9d5545e6c86ab7b425644008d825a5746e3223 unknown_commands=0
2026-12-03 20:45:22 UTC  DONE  all conditions hold
2026-12-03 20:45:39 UTC  DONE  all conditions hold
```
