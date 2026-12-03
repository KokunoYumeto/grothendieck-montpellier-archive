# How the run worked: Q8_86_8_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_86_8_025

Page: cote 8, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 08:56:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 08:48:04 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=36
2026-12-03 08:49:12 UTC  CROP  P04 P04_c01.jpg scan_box=1218,202,1433,259 size=700x186
2026-12-03 08:49:12 UTC  CROP  P05 P05_c01.jpg scan_box=381,277,779,340 size=700x111
2026-12-03 08:49:12 UTC  CROP  P08 P08_c01.jpg scan_box=471,324,672,391 size=700x233
2026-12-03 08:49:12 UTC  CROP  P13 P13_c01.jpg scan_box=558,611,811,703 size=700x255
2026-12-03 08:49:12 UTC  CROP  P16 P16_c01.jpg scan_box=460,716,655,833 size=700x420
2026-12-03 08:49:13 UTC  CROP  P17 P17_c01.jpg scan_box=1227,695,1381,757 size=700x282
2026-12-03 08:49:13 UTC  CROP  P20 P20_c01.jpg scan_box=593,920,941,1006 size=700x173
2026-12-03 08:49:13 UTC  CROP  P20 P20_c02.jpg scan_box=951,915,1262,996 size=700x182
2026-12-03 08:49:13 UTC  CROP  P21 P21_c01.jpg scan_box=1206,983,1564,1052 size=700x135
2026-12-03 08:49:14 UTC  CROP  P24 P24_c01.jpg scan_box=345,1197,658,1275 size=700x174
2026-12-03 08:49:14 UTC  CROP  P25 P25_c01.jpg scan_box=969,1317,1206,1370 size=700x157
2026-12-03 08:49:14 UTC  CROP  P26 P26_c01.jpg scan_box=817,1361,1446,1452 size=700x101
2026-12-03 08:49:14 UTC  CROP  P27 P27_c01.jpg scan_box=803,1435,1189,1508 size=700x132
2026-12-03 08:49:14 UTC  CROP  P27 P27_c02.jpg scan_box=1197,1436,1462,1503 size=700x177
2026-12-03 08:49:15 UTC  CROP  P30 P30_c01.jpg scan_box=576,1518,985,1608 size=700x154
2026-12-03 08:49:15 UTC  CROP  P30 P30_c02.jpg scan_box=955,1515,1484,1603 size=700x116
2026-12-03 08:49:15 UTC  CROP  P36 P36_c01.jpg scan_box=558,1936,1432,2020 size=700x67
2026-12-03 08:50:31 UTC  READINGS  places=15 letters=29 seen_sha256=866c80203550d7f74fc2e471abc461d794bb6e5eccbdb3c3f42b927905e643a9
2026-12-03 08:52:20 UTC  CROP  P05 P05_c02.jpg scan_box=571,274,744,337 size=700x255
2026-12-03 08:52:21 UTC  CROP  P30 P30_c03.jpg scan_box=893,1522,1079,1583 size=700x230
2026-12-03 08:52:21 UTC  CROP  P36 P36_c02.jpg scan_box=1158,1924,1483,2022 size=700x211
2026-12-03 08:56:15 UTC  APPLY  places=15 changed=11 page_sha256=d25a81c33ad3159e77293ff4eeee85b60c8e4ee5ec6086251951abdb1f802bde answers_sha256=a3d558a5fecb8a284fab77c2e042892a4e6aac609fbb24f52b5c38818e258eed unknown_commands=0
2026-12-03 08:56:16 UTC  DONE  all conditions hold
2026-12-03 08:56:57 UTC  DONE  all conditions hold
```
