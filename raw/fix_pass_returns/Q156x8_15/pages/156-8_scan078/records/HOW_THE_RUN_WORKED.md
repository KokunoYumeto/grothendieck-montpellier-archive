# How the run worked: Q156x8_15_156-8_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_15_156-8_078

Page: cote 156-8, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:18 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=27
2026-12-03 15:30:25 UTC  CROP  P03 P03_c01.jpg scan_box=959,222,1047,298 size=700x605
2026-12-03 15:30:26 UTC  CROP  P06 P06_c01.jpg scan_box=1520,631,1648,730 size=700x541
2026-12-03 15:30:27 UTC  CROP  P07 P07_c01.jpg scan_box=522,833,987,1012 size=700x269
2026-12-03 15:30:27 UTC  CROP  P08 P08_c01.jpg scan_box=559,845,639,995 size=373x700
2026-12-03 15:30:28 UTC  CROP  P09 P09_c01.jpg scan_box=641,938,796,1001 size=700x285
2026-12-03 15:30:29 UTC  CROP  P10 P10_c01.jpg scan_box=776,912,983,1016 size=700x352
2026-12-03 15:30:29 UTC  CROP  P11 P11_c01.jpg scan_box=735,1031,1036,1116 size=700x198
2026-12-03 15:30:30 UTC  CROP  P12 P12_c01.jpg scan_box=1119,872,1224,992 size=612x700
2026-12-03 15:30:31 UTC  CROP  P15 P15_c01.jpg scan_box=1231,1094,1363,1172 size=700x414
2026-12-03 15:30:31 UTC  CROP  P15 P15_c02.jpg scan_box=1449,1087,1649,1159 size=700x252
2026-12-03 15:30:32 UTC  CROP  P16 P16_c01.jpg scan_box=1165,1162,1653,1241 size=700x113
2026-12-03 15:30:33 UTC  CROP  P17 P17_c01.jpg scan_box=524,1237,1018,1411 size=700x247
2026-12-03 15:30:33 UTC  CROP  P18 P18_c01.jpg scan_box=573,1402,1218,1502 size=700x109
2026-12-03 15:30:34 UTC  CROP  P19 P19_c01.jpg scan_box=777,1492,949,1572 size=700x326
2026-12-03 15:30:35 UTC  CROP  P20 P20_c01.jpg scan_box=1231,1471,1338,1548 size=700x504
2026-12-03 15:30:36 UTC  CROP  P21 P21_c01.jpg scan_box=605,1597,983,1705 size=700x200
2026-12-03 15:30:36 UTC  CROP  P24 P24_c01.jpg scan_box=563,1888,678,2019 size=615x700
2026-12-03 15:30:37 UTC  CROP  P25 P25_c01.jpg scan_box=295,1982,905,2090 size=700x124
2026-12-03 15:30:38 UTC  CROP  P28 P28_c01.jpg scan_box=1093,2156,1398,2243 size=700x200
2026-12-03 15:30:39 UTC  CROP  P31 P31_c01.jpg scan_box=26,904,339,1127 size=700x499
2026-12-03 15:30:39 UTC  CROP  P31 P31_c02.jpg scan_box=35,910,489,1358 size=700x691
2026-12-03 15:30:40 UTC  CROP  P31 P31_c03.jpg scan_box=26,1200,414,1528 size=700x592
2026-12-03 15:33:02 UTC  CROP  P05 P05_c01.jpg scan_box=1126,576,1267,667 size=700x452
2026-12-03 15:34:29 UTC  READINGS  places=21 letters=40 seen_sha256=c229e3992aac3d1b54cb1e572cfae4bc0bf01d05cd2da793fa01df0203a4e092
2026-12-03 15:36:42 UTC  CROP  P31 P31_c04.jpg scan_box=49,1398,182,1524 size=700x663
2026-12-03 15:39:16 UTC  APPLY  places=21 changed=7 page_sha256=53b701989e4e13f8f2a25089cb450b922356d5911642da4e90a51e8dd2b47c81 answers_sha256=d7a39fc8367c663df6de4ed379349e5a72865f16ba7830cd2cb98fe2335d96d5 unknown_commands=0
2026-12-03 15:39:16 UTC  DONE  all conditions hold
2026-12-03 15:49:23 UTC  DONE  all conditions hold
```
