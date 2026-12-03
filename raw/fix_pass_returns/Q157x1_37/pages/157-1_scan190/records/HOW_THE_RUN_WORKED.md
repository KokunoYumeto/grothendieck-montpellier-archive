# How the run worked: Q157x1_37_157-1_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_37_157-1_190

Page: cote 157-1, scan 190. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:25 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=28
2026-12-03 15:54:43 UTC  CROP  P01 P01_c01.jpg scan_box=520,32,637,99 size=700x401
2026-12-03 15:54:43 UTC  CROP  P08 P08_c01.jpg scan_box=1030,676,1308,788 size=700x282
2026-12-03 15:54:43 UTC  CROP  P07 P07_c01.jpg scan_box=1369,578,1604,668 size=700x268 on=G02
2026-12-03 15:54:43 UTC  CROP  P14 P14_c01.jpg scan_box=252,1413,623,1495 size=700x155
2026-12-03 15:54:43 UTC  CROP  P16 P16_c01.jpg scan_box=1225,1306,1420,1463 size=700x564
2026-12-03 15:54:44 UTC  CROP  P17 P17_c01.jpg scan_box=704,1553,813,1651 size=700x629
2026-12-03 15:54:44 UTC  CROP  P19 P19_c01.jpg scan_box=577,1607,726,1742 size=700x634
2026-12-03 15:54:44 UTC  CROP  P20 P20_c01.jpg scan_box=799,1570,1495,1698 size=700x129 on=G04
2026-12-03 15:54:44 UTC  CROP  P24 P24_c01.jpg scan_box=259,2192,652,2268 size=700x135
2026-12-03 15:54:44 UTC  CROP  P25 P25_c01.jpg scan_box=823,2138,944,2234 size=700x555
2026-12-03 15:54:45 UTC  CROP  P28 P28_c01.jpg scan_box=1062,2125,1232,2218 size=700x383
2026-12-03 15:54:45 UTC  CROP  P29 P29_c01.jpg scan_box=18,85,393,381 size=700x553 on=M01
2026-12-03 15:54:45 UTC  CROP  P30 P30_c01.jpg scan_box=15,336,244,622 size=560x700 on=M01
2026-12-03 15:54:45 UTC  CROP  P30 P30_c02.jpg scan_box=14,653,320,1023 size=579x700 on=M01
2026-12-03 15:54:46 UTC  CROP  P31 P31_c01.jpg scan_box=19,1157,370,1918 size=323x700 on=G03
2026-12-03 15:56:55 UTC  READINGS  places=13 letters=13 seen_sha256=35ba1b821da60a68489182f64b72c5214f16179be4b84fafa34a500a79d91a79
2026-12-03 16:01:34 UTC  APPLY  places=13 changed=10 page_sha256=0ec60d788167bd68902c36bdd8c070287edeca069bb415d8b9afd93d14d4e12b answers_sha256=8ccbca681ea54468e7e3fb5449791c1a098fa0bb1dbd99a4d7dffb59fc80ded5 unknown_commands=0
2026-12-03 16:01:34 UTC  DONE  all conditions hold
2026-12-03 16:05:37 UTC  DONE  all conditions hold
```
