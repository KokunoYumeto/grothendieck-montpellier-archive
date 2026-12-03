# How the run worked: Q156x8_18_156-8_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_18_156-8_092

Page: cote 156-8, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 12:40:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:36:24 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=17
2026-12-03 12:36:58 UTC  CROP  P01 P01_c01.jpg scan_box=316,131,484,211 size=700x333
2026-12-03 12:36:58 UTC  CROP  P01 P01_c02.jpg scan_box=1101,126,1349,216 size=700x254
2026-12-03 12:36:58 UTC  CROP  P02 P02_c01.jpg scan_box=1385,48,1673,200 size=700x369
2026-12-03 12:36:58 UTC  CROP  P03 P03_c01.jpg scan_box=791,332,1023,418 size=700x259
2026-12-03 12:36:58 UTC  CROP  P03 P03_c02.jpg scan_box=1117,347,1499,446 size=700x181
2026-12-03 12:36:58 UTC  CROP  P04 P04_c01.jpg scan_box=332,497,575,579 size=700x236
2026-12-03 12:36:58 UTC  CROP  P04 P04_c02.jpg scan_box=991,577,1456,667 size=700x135
2026-12-03 12:36:59 UTC  CROP  P05 P05_c01.jpg scan_box=399,913,477,978 size=700x583
2026-12-03 12:36:59 UTC  CROP  P06 P06_c01.jpg scan_box=479,966,868,1058 size=700x166
2026-12-03 12:36:59 UTC  CROP  P07 P07_c01.jpg scan_box=929,1259,1416,1382 size=700x177
2026-12-03 12:36:59 UTC  CROP  P07 P07_c02.jpg scan_box=870,1374,1362,1442 size=700x97
2026-12-03 12:36:59 UTC  CROP  P08 P08_c01.jpg scan_box=867,1599,1412,1684 size=700x109
2026-12-03 12:36:59 UTC  CROP  P09 P09_c01.jpg scan_box=643,1719,829,1800 size=700x305
2026-12-03 12:36:59 UTC  CROP  P09 P09_c02.jpg scan_box=1224,1712,1468,1788 size=700x218
2026-12-03 12:37:00 UTC  CROP  P10 P10_c01.jpg scan_box=664,1806,1118,1884 size=700x120
2026-12-03 12:37:00 UTC  CROP  P12 P12_c01.jpg scan_box=1014,1878,1141,1937 size=700x325
2026-12-03 12:37:00 UTC  CROP  P13 P13_c01.jpg scan_box=851,2061,1191,2122 size=700x126
2026-12-03 12:37:00 UTC  CROP  P15 P15_c01.jpg scan_box=823,2188,1035,2260 size=700x238
2026-12-03 12:37:00 UTC  CROP  P17 P17_c01.jpg scan_box=1117,2258,1225,2319 size=700x395
2026-12-03 12:37:00 UTC  CROP  P18 P18_c01.jpg scan_box=1261,191,1655,374 size=700x325 on=G01
2026-12-03 12:37:00 UTC  CROP  P21 P21_c01.jpg scan_box=48,612,404,873 size=700x513
2026-12-03 12:37:01 UTC  CROP  P21 P21_c02.jpg scan_box=53,799,391,985 size=700x385
2026-12-03 12:38:13 UTC  READINGS  places=16 letters=29 seen_sha256=4ba65265c265fee71a1761a38509f1d0b6f08e2e09a44cf9bd935acfd5ce92b5
2026-12-03 12:38:59 UTC  CROP  P07 P07_c03.jpg scan_box=793,1316,918,1372 size=700x314
2026-12-03 12:39:00 UTC  CROP  P18 P18_c02.jpg scan_box=1356,235,1625,298 size=700x164 on=G01
2026-12-03 12:39:00 UTC  CROP  P10 P10_c02.jpg scan_box=712,1806,842,1880 size=700x398
2026-12-03 12:40:33 UTC  APPLY  places=16 changed=6 page_sha256=9ef5fcb4063bdb7d2590c23a0a01c34c249ce98994fbc9204d20431e4770b7fd answers_sha256=31029e588950bb15626aa794088df16febab43bdfc085d6db8cc4ce781eb0ffe unknown_commands=0
2026-12-03 12:40:33 UTC  DONE  all conditions hold
```
