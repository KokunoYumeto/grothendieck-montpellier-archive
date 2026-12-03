# How the run worked: Q64_22_64_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_22_64_062

Page: cote 64, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:10 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=39
2026-12-03 15:28:23 UTC  CROP  P02 P02_c01.jpg scan_box=1228,79,1360,160 size=700x430
2026-12-03 15:28:23 UTC  CROP  P03 P03_c01.jpg scan_box=570,142,713,261 size=700x583
2026-12-03 15:28:24 UTC  CROP  P04 P04_c01.jpg scan_box=735,149,858,226 size=700x438
2026-12-03 15:28:24 UTC  CROP  P09 P09_c01.jpg scan_box=740,574,971,666 size=700x279
2026-12-03 15:28:24 UTC  CROP  P11 P11_c01.jpg scan_box=862,682,988,770 size=700x489
2026-12-03 15:28:24 UTC  CROP  P13 P13_c01.jpg scan_box=1062,762,1310,869 size=700x302
2026-12-03 15:28:25 UTC  CROP  P14 P14_c01.jpg scan_box=1311,769,1426,848 size=700x481
2026-12-03 15:28:25 UTC  CROP  P15 P15_c01.jpg scan_box=940,1021,1034,1111 size=700x670
2026-12-03 15:28:25 UTC  CROP  P17 P17_c01.jpg scan_box=599,1099,773,1219 size=700x483
2026-12-03 15:28:25 UTC  CROP  P18 P18_c01.jpg scan_box=688,1168,965,1267 size=700x250
2026-12-03 15:28:26 UTC  CROP  P19 P19_c01.jpg scan_box=987,1139,1178,1252 size=700x414
2026-12-03 15:28:26 UTC  CROP  P20 P20_c01.jpg scan_box=1191,1115,1498,1201 size=700x196
2026-12-03 15:28:26 UTC  CROP  P21 P21_c01.jpg scan_box=1323,1015,1658,1115 size=700x209
2026-12-03 15:28:26 UTC  CROP  P23 P23_c01.jpg scan_box=287,1453,450,1551 size=700x421
2026-12-03 15:28:27 UTC  CROP  P24 P24_c01.jpg scan_box=613,1352,788,1484 size=700x528
2026-12-03 15:28:27 UTC  CROP  P29 P29_c01.jpg scan_box=1115,1601,1513,1711 size=700x193
2026-12-03 15:28:27 UTC  CROP  P30 P30_c01.jpg scan_box=992,1707,1131,1839 size=700x665
2026-12-03 15:28:27 UTC  CROP  P31 P31_c01.jpg scan_box=1211,1655,1641,1812 size=700x256
2026-12-03 15:28:27 UTC  CROP  P32 P32_c01.jpg scan_box=942,1861,1378,2000 size=700x223
2026-12-03 15:28:28 UTC  CROP  P33 P33_c01.jpg scan_box=671,1992,967,2106 size=700x270
2026-12-03 15:28:28 UTC  CROP  P34 P34_c01.jpg scan_box=858,2044,1279,2174 size=700x216
2026-12-03 15:28:28 UTC  CROP  P38 P38_c01.jpg scan_box=510,2238,625,2329 size=700x554
2026-12-03 15:29:46 UTC  READINGS  places=22 letters=44 seen_sha256=0e49e3bb8b1c799b9c6200dc2f41bc95ecd4b9c56b149f5ae5142fffab504234
2026-12-03 15:30:23 UTC  CROP  P31 P31_c02.jpg scan_box=1542,1674,1602,1738 size=656x700
2026-12-03 15:30:23 UTC  CROP  X01 X01_c01.jpg scan_box=855,2039,1255,2175 size=700x238 on=G04
2026-12-03 15:33:59 UTC  APPLY  places=22 changed=9 page_sha256=42f9f1dcd7e2f5b334a709bcc28d83c7e85bcbbc307f0ece737807f84be474ad answers_sha256=0443f64379c3f7675a13a5aca03e751ae6efc374693e6e0e5f96da337519d535 unknown_commands=0
2026-12-03 15:33:59 UTC  DONE  all conditions hold
```
