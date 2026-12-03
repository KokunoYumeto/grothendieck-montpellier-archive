# How the run worked: Q156x7_03_156-7_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_03_156-7_020

Page: cote 156-7, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 11:48:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:44:23 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=23
2026-12-03 11:45:16 UTC  CROP  P02 P02_c01.jpg scan_box=1078,99,1148,169 size=700x700
2026-12-03 11:45:16 UTC  CROP  P03 P03_c01.jpg scan_box=453,205,571,276 size=700x421
2026-12-03 11:45:16 UTC  CROP  P03 P03_c02.jpg scan_box=1173,182,1252,260 size=700x691
2026-12-03 11:45:16 UTC  CROP  P04 P04_c01.jpg scan_box=528,312,717,399 size=700x322
2026-12-03 11:45:16 UTC  CROP  P07 P07_c01.jpg scan_box=532,858,822,938 size=700x193
2026-12-03 11:45:17 UTC  CROP  P09 P09_c01.jpg scan_box=1520,983,1663,1070 size=700x426
2026-12-03 11:45:17 UTC  CROP  P10 P10_c01.jpg scan_box=742,1255,1152,1334 size=700x135
2026-12-03 11:45:17 UTC  CROP  P11 P11_c01.jpg scan_box=517,1476,1231,1570 size=700x92
2026-12-03 11:45:17 UTC  CROP  P12 P12_c01.jpg scan_box=548,1520,929,1656 size=700x250
2026-12-03 11:45:17 UTC  CROP  P13 P13_c01.jpg scan_box=1324,1520,1456,1597 size=700x408
2026-12-03 11:45:18 UTC  CROP  P15 P15_c01.jpg scan_box=628,1831,941,1929 size=700x219
2026-12-03 11:45:18 UTC  CROP  P17 P17_c01.jpg scan_box=1390,1818,1662,1901 size=700x214
2026-12-03 11:45:18 UTC  CROP  P18 P18_c01.jpg scan_box=1026,1914,1285,1992 size=700x211
2026-12-03 11:45:18 UTC  CROP  P20 P20_c01.jpg scan_box=878,2095,1130,2184 size=700x247
2026-12-03 11:45:18 UTC  CROP  P21 P21_c01.jpg scan_box=325,2192,578,2276 size=700x232
2026-12-03 11:45:18 UTC  CROP  P23 P23_c01.jpg scan_box=1037,2241,1221,2322 size=700x308
2026-12-03 11:46:20 UTC  READINGS  places=22 letters=42 seen_sha256=a4a40524a054123b8b4c6f54095a73a516cc060f3a60a602bbf4484c68f45d9a
2026-12-03 11:46:55 UTC  CROP  P01 P01_c01.jpg scan_box=452,100,646,181 size=700x292
2026-12-03 11:46:55 UTC  CROP  P07 P07_c02.jpg scan_box=545,935,659,998 size=700x387
2026-12-03 11:46:55 UTC  CROP  P11 P11_c02.jpg scan_box=294,1577,348,1748 size=221x700
2026-12-03 11:46:56 UTC  CROP  P22 P22_c01.jpg scan_box=325,2261,427,2341 size=700x549
2026-12-03 11:48:27 UTC  APPLY  places=22 changed=10 page_sha256=48432fd40a84bf68a4311e01ccf8fb4cbe7bcf5c3e91ebebf343fac60ac52797 answers_sha256=415145866b3322306f15965a4345491ee97c404fd38a1b03fbc12b02d51d8e28 unknown_commands=0
2026-12-03 11:48:27 UTC  DONE  all conditions hold
```
