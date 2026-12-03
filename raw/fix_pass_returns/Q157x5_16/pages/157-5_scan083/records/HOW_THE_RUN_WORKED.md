# How the run worked: Q157x5_16_157-5_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_16_157-5_083

Page: cote 157-5, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:47 UTC.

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
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:21 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=21
2026-12-03 15:58:55 UTC  CROP  P01 P01_c01.jpg scan_box=382,150,826,255 size=700x166
2026-12-03 15:58:55 UTC  CROP  P03 P03_c01.jpg scan_box=1318,144,1641,240 size=700x208
2026-12-03 15:58:56 UTC  CROP  P04 P04_c01.jpg scan_box=1340,250,1406,322 size=642x700
2026-12-03 15:58:56 UTC  CROP  P09 P09_c01.jpg scan_box=1037,894,1268,1017 size=700x373
2026-12-03 15:58:56 UTC  CROP  P09 P09_c02.jpg scan_box=1026,1144,1303,1325 size=700x457
2026-12-03 15:58:57 UTC  CROP  P12 P12_c01.jpg scan_box=671,1548,894,1649 size=700x317
2026-12-03 15:58:57 UTC  CROP  P13 P13_c01.jpg scan_box=1074,1517,1418,1615 size=700x199
2026-12-03 15:58:57 UTC  CROP  P14 P14_c01.jpg scan_box=777,1637,836,1701 size=645x700
2026-12-03 15:58:58 UTC  CROP  P15 P15_c01.jpg scan_box=961,1657,1409,1769 size=700x175
2026-12-03 15:58:58 UTC  CROP  P16 P16_c01.jpg scan_box=1412,1658,1515,1733 size=700x510
2026-12-03 15:58:58 UTC  CROP  P18 P18_c01.jpg scan_box=700,1983,785,2059 size=700x626 on=G04
2026-12-03 15:58:59 UTC  CROP  P20 P20_c01.jpg scan_box=715,2157,1075,2236 size=700x154
2026-12-03 16:00:47 UTC  READINGS  places=11 letters=11 seen_sha256=9c69539bbd2037ea8300667ca5bfccc8ef823ddc12a716e5a83d49899f7c0e44
2026-12-03 16:01:55 UTC  CROP  P09 P09_c03.jpg scan_box=1207,1031,1293,1095 size=700x521
2026-12-03 16:02:47 UTC  APPLY  places=11 changed=10 page_sha256=b9952f0111e8d3e73163117fd922914255b6569969c5d79791afd6263933e107 answers_sha256=774bf8db2173810e89674f637bdecc7a4a8784e675c164ba425d83bd2c30aeb0 unknown_commands=0
2026-12-03 16:02:47 UTC  DONE  all conditions hold
```
