# How the run worked: Q153_01_153_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q153_01_153_006

Page: cote 153, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 12:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:12 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=37
2026-12-03 12:02:25 UTC  CROP  P02 P02_c01.jpg scan_box=1476,119,1878,237 size=700x205
2026-12-03 12:02:25 UTC  CROP  P03 P03_c01.jpg scan_box=761,260,1050,342 size=700x199
2026-12-03 12:02:25 UTC  CROP  P04 P04_c01.jpg scan_box=1119,375,1957,509 size=700x112
2026-12-03 12:02:25 UTC  CROP  P05 P05_c01.jpg scan_box=763,570,1006,668 size=700x282
2026-12-03 12:02:25 UTC  CROP  P06 P06_c01.jpg scan_box=1383,580,1469,664 size=700x684
2026-12-03 12:02:26 UTC  CROP  P07 P07_c01.jpg scan_box=1795,582,2181,672 size=700x163
2026-12-03 12:02:26 UTC  CROP  P08 P08_c01.jpg scan_box=658,693,1015,780 size=700x171
2026-12-03 12:02:26 UTC  CROP  P09 P09_c01.jpg scan_box=1096,692,1363,763 size=700x186
2026-12-03 12:02:26 UTC  CROP  P10 P10_c01.jpg scan_box=731,1061,952,1208 size=700x466
2026-12-03 12:02:26 UTC  CROP  P10 P10_c02.jpg scan_box=1231,1051,1466,1204 size=700x456
2026-12-03 12:02:27 UTC  CROP  P11 P11_c01.jpg scan_box=253,1260,520,1369 size=700x286
2026-12-03 12:02:27 UTC  CROP  P12 P12_c01.jpg scan_box=1320,1222,1574,1334 size=700x309
2026-12-03 12:02:27 UTC  CROP  P13 P13_c01.jpg scan_box=1591,1242,1763,1333 size=700x370
2026-12-03 12:02:27 UTC  CROP  P14 P14_c01.jpg scan_box=1759,1222,2029,1330 size=700x280
2026-12-03 12:02:27 UTC  CROP  P15 P15_c01.jpg scan_box=1145,1346,1676,1478 size=700x174
2026-12-03 12:02:28 UTC  CROP  P15 P15_c02.jpg scan_box=1677,1339,1931,1457 size=700x325
2026-12-03 12:02:28 UTC  CROP  P16 P16_c01.jpg scan_box=910,1472,1430,1571 size=700x133 on=G03
2026-12-03 12:02:28 UTC  CROP  P17 P17_c01.jpg scan_box=1468,1462,1778,1584 size=700x275 on=G03
2026-12-03 12:02:28 UTC  CROP  P18 P18_c01.jpg scan_box=1386,1611,1959,1716 size=700x128
2026-12-03 12:02:28 UTC  CROP  P19 P19_c01.jpg scan_box=335,1718,869,1819 size=700x132
2026-12-03 12:02:28 UTC  CROP  P21 P21_c01.jpg scan_box=1735,1833,2106,1903 size=700x132
2026-12-03 12:02:29 UTC  CROP  P23 P23_c01.jpg scan_box=963,1917,1309,2001 size=700x170
2026-12-03 12:02:29 UTC  CROP  P24 P24_c01.jpg scan_box=208,2066,449,2156 size=700x261
2026-12-03 12:02:29 UTC  CROP  P26 P26_c01.jpg scan_box=1770,2006,2081,2110 size=700x234
2026-12-03 12:02:29 UTC  CROP  P29 P29_c01.jpg scan_box=1343,2235,2084,2379 size=700x136
2026-12-03 12:02:29 UTC  CROP  P31 P31_c01.jpg scan_box=1588,2339,1788,2447 size=700x378
2026-12-03 12:02:29 UTC  CROP  P32 P32_c01.jpg scan_box=466,2439,1184,2526 size=700x85
2026-12-03 12:02:30 UTC  CROP  P32 P32_c02.jpg scan_box=1477,2448,1823,2522 size=700x150
2026-12-03 12:02:30 UTC  CROP  P35 P35_c01.jpg scan_box=406,2702,547,2766 size=700x318
2026-12-03 12:02:30 UTC  CROP  P37 P37_c01.jpg scan_box=300,2797,392,2855 size=700x441
2026-12-03 12:03:46 UTC  CROP  P12 P12_c02.jpg scan_box=1510,1239,1556,1292 size=608x700 on=G03
2026-12-03 12:03:46 UTC  CROP  P17 P17_c02.jpg scan_box=1629,1472,1755,1570 size=700x544 on=G03
2026-12-03 12:03:46 UTC  CROP  P18 P18_c02.jpg scan_box=1706,1579,1975,1676 size=700x252 on=G03
2026-12-03 12:03:46 UTC  CROP  P32 P32_c03.jpg scan_box=830,2441,1047,2519 size=700x252 on=G05
2026-12-03 12:03:46 UTC  CROP  P37 P37_c02.jpg scan_box=1701,2624,2194,2822 size=700x281 on=page.jpg
2026-12-03 12:05:14 UTC  READINGS  places=27 letters=54 seen_sha256=e69853c21534fe77977e0cbe8b8d3714f4c5812ae23dcc852f48df25af7f38ab
2026-12-03 12:08:17 UTC  CROP  X01 X01_c01.jpg scan_box=1449,2137,1883,2242 size=700x169 on=G05
2026-12-03 12:10:13 UTC  APPLY  places=27 changed=9 page_sha256=2f0acfaf6dffa2d670c12e9687965a330a6cd084dd33597349a7cbd00cd9cdcb answers_sha256=55225795dcb0f0b588577dddea29a7909b175597b41dbf000453e6044e17fd12 unknown_commands=1
2026-12-03 12:10:13 UTC  DONE  all conditions hold
2026-12-03 12:11:53 UTC  APPLY  places=27 changed=9 page_sha256=577394cc9c8afbd8c14f31d9f964b2dc37aa9d06e1ae2e1283555947c4f97e10 answers_sha256=62451a6b4b70661cd98908e085faf88af8562f0d4ebe8c25377684e0d7f11b88 unknown_commands=0
2026-12-03 12:11:53 UTC  DONE  all conditions hold
```
