# How the run worked: Q157x3_19_157-3_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_19_157-3_094

Page: cote 157-3, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:32 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=19
2026-12-03 15:56:18 UTC  CROP  P02 P02_c01.jpg scan_box=649,155,893,232 size=700x221
2026-12-03 15:56:18 UTC  CROP  P03 P03_c01.jpg scan_box=260,385,430,481 size=700x395
2026-12-03 15:56:19 UTC  CROP  P04 P04_c01.jpg scan_box=624,422,822,512 size=700x318
2026-12-03 15:56:19 UTC  CROP  P06 P06_c01.jpg scan_box=610,724,774,802 size=700x333
2026-12-03 15:56:19 UTC  CROP  P08 P08_c01.jpg scan_box=939,926,1327,1040 size=700x206
2026-12-03 15:56:19 UTC  CROP  P10 P10_c01.jpg scan_box=599,1183,850,1339 size=700x435
2026-12-03 15:56:20 UTC  CROP  P10 P10_c02.jpg scan_box=795,1187,1164,1396 size=700x396
2026-12-03 15:56:20 UTC  CROP  P12 P12_c01.jpg scan_box=1330,1606,1433,1668 size=700x421
2026-12-03 15:56:20 UTC  CROP  P14 P14_c01.jpg scan_box=906,1659,1355,1759 size=700x156
2026-12-03 15:56:21 UTC  CROP  P16 P16_c01.jpg scan_box=346,1959,450,2049 size=700x606
2026-12-03 15:56:21 UTC  CROP  P17 P17_c01.jpg scan_box=1157,1996,1514,2072 size=700x149
2026-12-03 15:56:21 UTC  CROP  P19 P19_c01.jpg scan_box=661,2263,763,2340 size=700x528
2026-12-03 15:56:21 UTC  CROP  P20 P20_c01.jpg scan_box=16,1074,386,1398 size=700x613 on=G02
2026-12-03 15:58:02 UTC  READINGS  places=12 letters=12 seen_sha256=f87392c5ef5ba995b13bc2527088bf89c073303d90647985947ded6a7bc602ec
2026-12-03 16:00:30 UTC  CROP  P02 P02_c02.jpg scan_box=728,104,866,213 size=700x553
2026-12-03 16:03:18 UTC  APPLY  places=12 changed=11 page_sha256=9d383191972c550265f978f0c84ff9758261970a011dbb222d1e33c08579f10f answers_sha256=13e4b9ac6946e574a9a2cfc2dce3175bc00a2ee5f4d912e8d9393fcd72cac8f8 unknown_commands=0
2026-12-03 16:03:18 UTC  DONE  all conditions hold
```
