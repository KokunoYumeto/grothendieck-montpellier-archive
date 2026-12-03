# How the run worked: Q156x9_27_156-9_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_27_156-9_137

Page: cote 156-9, scan 137. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:59:46 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=18
2026-12-03 15:00:48 UTC  CROP  P01 P01_c01.jpg scan_box=1165,351,1621,439 size=700x135
2026-12-03 15:00:48 UTC  CROP  P02 P02_c01.jpg scan_box=704,583,834,657 size=700x398
2026-12-03 15:00:49 UTC  CROP  P03 P03_c01.jpg scan_box=269,874,349,954 size=700x700
2026-12-03 15:00:49 UTC  CROP  P04 P04_c01.jpg scan_box=759,858,976,936 size=700x252
2026-12-03 15:00:49 UTC  CROP  P05 P05_c01.jpg scan_box=272,987,371,1088 size=686x700
2026-12-03 15:00:49 UTC  CROP  P06 P06_c01.jpg scan_box=618,992,708,1067 size=700x583
2026-12-03 15:00:50 UTC  CROP  P07 P07_c01.jpg scan_box=1343,1169,1441,1223 size=700x386
2026-12-03 15:00:50 UTC  CROP  P08 P08_c01.jpg scan_box=390,1423,545,1509 size=700x388
2026-12-03 15:00:50 UTC  CROP  P09 P09_c01.jpg scan_box=264,1540,540,1629 size=700x226
2026-12-03 15:00:50 UTC  CROP  P10 P10_c01.jpg scan_box=266,1640,393,1748 size=700x595
2026-12-03 15:00:51 UTC  CROP  P11 P11_c01.jpg scan_box=1338,1711,1471,1780 size=700x363
2026-12-03 15:00:51 UTC  CROP  P12 P12_c01.jpg scan_box=263,1846,405,1950 size=700x513
2026-12-03 15:00:51 UTC  CROP  P13 P13_c01.jpg scan_box=745,1936,1387,2076 size=700x153
2026-12-03 15:00:51 UTC  CROP  P14 P14_c01.jpg scan_box=752,2017,1129,2077 size=700x111
2026-12-03 15:00:52 UTC  CROP  P15 P15_c01.jpg scan_box=1000,2040,1343,2154 size=700x233
2026-12-03 15:00:52 UTC  CROP  P16 P16_c01.jpg scan_box=274,2220,397,2287 size=700x381
2026-12-03 15:00:52 UTC  CROP  P17 P17_c01.jpg scan_box=392,2197,534,2293 size=700x473
2026-12-03 15:02:03 UTC  READINGS  places=17 letters=30 seen_sha256=322159bdbd59b6377441ae3315f16ce0fe4a97920cb6d597e998eca9c685434d
2026-12-03 15:03:08 UTC  CROP  P11 P11_c02.jpg scan_box=1482,1723,1565,1785 size=700x523 on=G04
2026-12-03 15:03:59 UTC  APPLY  places=17 changed=8 page_sha256=371aeb4cfcd6454ee4e374a300623901a6cbb3c960701b1efaf7733825f8c7ec answers_sha256=013a1bfb9b6c561777e699be48ce8b6b81684014d85414d899f0b5877df12efe unknown_commands=0
2026-12-03 15:04:00 UTC  DONE  all conditions hold
```
