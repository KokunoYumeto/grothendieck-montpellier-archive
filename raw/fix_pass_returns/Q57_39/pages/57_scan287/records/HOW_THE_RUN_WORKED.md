# How the run worked: Q57_39_57_287

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_39_57_287

Page: cote 57, scan 287. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:41 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=25
2026-12-03 14:54:49 UTC  CROP  P01 P01_c01.jpg scan_box=315,103,635,180 size=700x168
2026-12-03 14:54:49 UTC  CROP  P02 P02_c01.jpg scan_box=692,104,922,199 size=700x289
2026-12-03 14:54:49 UTC  CROP  P04 P04_c01.jpg scan_box=488,378,640,453 size=700x345
2026-12-03 14:54:50 UTC  CROP  P05 P05_c01.jpg scan_box=1065,382,1279,459 size=700x252
2026-12-03 14:54:50 UTC  CROP  P07 P07_c01.jpg scan_box=1480,471,1658,566 size=700x374
2026-12-03 14:54:50 UTC  CROP  P08 P08_c01.jpg scan_box=454,742,593,835 size=700x468
2026-12-03 14:54:50 UTC  CROP  P08 P08_c02.jpg scan_box=985,707,1163,817 size=700x433
2026-12-03 14:54:50 UTC  CROP  P09 P09_c01.jpg scan_box=561,929,713,1019 size=700x414
2026-12-03 14:54:50 UTC  CROP  P10 P10_c01.jpg scan_box=1004,923,1133,1003 size=700x434
2026-12-03 14:54:51 UTC  CROP  P12 P12_c01.jpg scan_box=1106,1029,1187,1084 size=700x475
2026-12-03 14:54:51 UTC  CROP  P13 P13_c01.jpg scan_box=718,1146,911,1220 size=700x268
2026-12-03 14:54:51 UTC  CROP  P13 P13_c02.jpg scan_box=1096,1012,1231,1127 size=700x596
2026-12-03 14:54:51 UTC  CROP  P14 P14_c01.jpg scan_box=842,1417,1095,1508 size=700x252
2026-12-03 14:55:18 UTC  CROP  P15 P15_c01.jpg scan_box=252,1620,508,1717 size=700x265
2026-12-03 14:55:19 UTC  CROP  P16 P16_c01.jpg scan_box=1107,1649,1267,1725 size=700x332
2026-12-03 14:55:19 UTC  CROP  P17 P17_c01.jpg scan_box=337,1730,549,1844 size=700x376
2026-12-03 14:55:19 UTC  CROP  P18 P18_c01.jpg scan_box=1269,1719,1460,1827 size=700x396
2026-12-03 14:55:19 UTC  CROP  P19 P19_c01.jpg scan_box=335,1845,589,1931 size=700x237
2026-12-03 14:55:19 UTC  CROP  P21 P21_c01.jpg scan_box=1138,1828,1645,1955 size=700x175
2026-12-03 14:55:20 UTC  CROP  P22 P22_c01.jpg scan_box=350,1937,569,1999 size=700x198
2026-12-03 14:55:20 UTC  CROP  P23 P23_c01.jpg scan_box=808,1922,1363,2012 size=700x114
2026-12-03 14:55:20 UTC  CROP  P24 P24_c01.jpg scan_box=374,2019,656,2101 size=700x204
2026-12-03 14:55:20 UTC  CROP  P25 P25_c01.jpg scan_box=962,2022,1253,2107 size=700x204
2026-12-03 14:55:46 UTC  CROP  P13 P13_c03.jpg scan_box=762,1076,931,1134 size=700x240
2026-12-03 14:55:47 UTC  CROP  P14 P14_c02.jpg scan_box=1140,1405,1643,1498 size=700x129
2026-12-03 14:56:43 UTC  READINGS  places=21 letters=41 seen_sha256=0225df63f64aae20b53429e651c1c5320e629d9666961e5930ecdda75b5b2a1e
2026-12-03 14:59:03 UTC  CROP  X01 X01_c01.jpg scan_box=252,1620,508,1717 size=700x265 on=G03
2026-12-03 15:00:48 UTC  APPLY  places=21 changed=13 page_sha256=5333fb66fa0f70407eb1e494a79cf2be036dc966fe6ecf0563e18e2d42d97ca2 answers_sha256=1b51c3301ce53c66ccea8c3cf9d3cebfcb139b8f28122491d690568147d50b4f unknown_commands=0
2026-12-03 15:00:48 UTC  DONE  all conditions hold
```
