# How the run worked: Q157x3_21_157-3_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_21_157-3_102

Page: cote 157-3, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 17:01:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:00 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=64
2026-12-03 16:57:57 UTC  CROP  P01 P01_c01.jpg scan_box=446,91,688,164 size=700x211
2026-12-03 16:57:57 UTC  CROP  P05 P05_c01.jpg scan_box=350,318,639,404 size=700x208
2026-12-03 16:57:57 UTC  CROP  P06 P06_c01.jpg scan_box=713,315,900,388 size=700x273
2026-12-03 16:57:58 UTC  CROP  P14 P14_c01.jpg scan_box=288,664,408,756 size=700x537
2026-12-03 16:57:58 UTC  CROP  P24 P24_c01.jpg scan_box=1028,888,1149,960 size=700x417
2026-12-03 16:57:58 UTC  CROP  P44 P44_c01.jpg scan_box=856,1527,907,1588 size=585x700 on=G04
2026-12-03 16:57:58 UTC  CROP  P45 P45_c01.jpg scan_box=950,1499,1066,1554 size=700x332 on=G04
2026-12-03 16:57:59 UTC  CROP  P58 P58_c01.jpg scan_box=521,2164,670,2222 size=700x272
2026-12-03 16:57:59 UTC  CROP  P60 P60_c01.jpg scan_box=1422,2132,1514,2194 size=700x472
2026-12-03 16:57:59 UTC  CROP  P61 P61_c01.jpg scan_box=930,2215,1113,2277 size=700x237
2026-12-03 16:58:00 UTC  CROP  P63 P63_c01.jpg scan_box=1333,2198,1385,2268 size=520x700
2026-12-03 16:58:43 UTC  CROP  P38 P38_c01.jpg scan_box=898,1334,1188,1428 size=700x227 on=G03
2026-12-03 16:59:08 UTC  READINGS  places=11 letters=11 seen_sha256=9d8517fda6f2528a87d0d55268edc081667ac1a359a36fb97d98cc7876c2e7e8
2026-12-03 17:00:03 UTC  CROP  X01 X01_c01.jpg scan_box=1208,172,1410,259 size=700x301 on=G01
2026-12-03 17:01:19 UTC  APPLY  places=11 changed=6 page_sha256=71c0aee5435b80f068246342835b4b0f6bf642e39895ebdbd362e2bc3646998f answers_sha256=ce5876f9ebe038e52925a87c6a3110e7314b42a4c6d54d8632e5e62b58beba29 unknown_commands=0
2026-12-03 17:01:21 UTC  DONE  all conditions hold
```
