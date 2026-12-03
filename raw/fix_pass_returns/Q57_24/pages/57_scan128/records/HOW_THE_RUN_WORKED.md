# How the run worked: Q57_24_57_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_24_57_128

Page: cote 57, scan 128. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:32:15 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=17
2026-12-03 14:33:13 UTC  CROP  P01 P01_c01.jpg scan_box=1446,142,1631,229 size=700x329
2026-12-03 14:33:13 UTC  CROP  P02 P02_c01.jpg scan_box=608,220,777,317 size=700x402
2026-12-03 14:33:13 UTC  CROP  P05 P05_c01.jpg scan_box=1009,332,1230,406 size=700x234
2026-12-03 14:33:13 UTC  CROP  P06 P06_c01.jpg scan_box=1258,317,1483,406 size=700x277
2026-12-03 14:33:14 UTC  CROP  P07 P07_c01.jpg scan_box=1469,314,1637,396 size=700x342
2026-12-03 14:33:14 UTC  CROP  P08 P08_c01.jpg scan_box=256,398,527,508 size=700x284
2026-12-03 14:33:14 UTC  CROP  P09 P09_c01.jpg scan_box=640,385,1309,467 size=700x86
2026-12-03 14:33:14 UTC  CROP  P09 P09_c02.jpg scan_box=840,581,1581,677 size=700x91
2026-12-03 14:33:14 UTC  CROP  P09 P09_c03.jpg scan_box=189,487,950,573 size=700x79
2026-12-03 14:33:14 UTC  CROP  P10 P10_c01.jpg scan_box=716,666,1003,750 size=700x205
2026-12-03 14:33:14 UTC  CROP  P11 P11_c01.jpg scan_box=779,734,854,824 size=583x700
2026-12-03 14:33:15 UTC  CROP  P12 P12_c01.jpg scan_box=883,931,1412,1036 size=700x139
2026-12-03 14:33:15 UTC  CROP  P14 P14_c01.jpg scan_box=631,1159,765,1250 size=700x475
2026-12-03 14:33:15 UTC  CROP  P15 P15_c01.jpg scan_box=939,1158,1060,1230 size=700x417
2026-12-03 14:33:15 UTC  CROP  P16 P16_c01.jpg scan_box=292,1270,594,1336 size=700x153
2026-12-03 14:33:15 UTC  CROP  P17 P17_c01.jpg scan_box=286,1364,772,1481 size=700x169
2026-12-03 14:33:15 UTC  CROP  P18 P18_c01.jpg scan_box=19,205,324,400 size=700x448 on=page.jpg
2026-12-03 14:33:16 UTC  CROP  P19 P19_c01.jpg scan_box=15,434,332,755 size=691x700 on=page.jpg
2026-12-03 14:34:24 UTC  CROP  P09 P09_c04.jpg scan_box=1196,560,1377,658 size=700x379
2026-12-03 14:34:58 UTC  READINGS  places=16 letters=32 seen_sha256=14ed21966141515ad46d1c7a43c93d47ab7dda71530a5308ecce90895ac4f0e1
2026-12-03 14:36:37 UTC  CROP  X01 X01_c01.jpg scan_box=457,327,634,415 size=700x348 on=G01
2026-12-03 14:36:37 UTC  CROP  X02 X02_c01.jpg scan_box=823,320,962,403 size=700x418 on=G01
2026-12-03 14:38:00 UTC  APPLY  places=16 changed=7 page_sha256=0f29a73d93abe5a93bfa36e947805deb3e665d85742bcf0357aef53968068c95 answers_sha256=c85f4b13e167f2c05098562439f3b3cd55bc17a0a04e9b00860ab4990e50dc64 unknown_commands=0
2026-12-03 14:38:00 UTC  DONE  all conditions hold
2026-12-03 14:45:25 UTC  DONE  all conditions hold
```
