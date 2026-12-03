# How the run worked: Q57_10_57_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_10_57_086

Page: cote 57, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| PLAIN | 10 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:49 UTC  PLACES  places=31 pictures=1 his=0 placed_by_map=0
2026-12-03 15:17:08 UTC  CROP  P01 P01_c01.jpg scan_box=175,144,316,457 size=315x700 on=page.jpg
2026-12-03 15:17:08 UTC  CROP  P02 P02_c01.jpg scan_box=297,140,404,251 size=675x700 on=page.jpg
2026-12-03 15:17:08 UTC  CROP  P03 P03_c01.jpg scan_box=373,136,510,377 size=398x700 on=page.jpg
2026-12-03 15:17:09 UTC  CROP  P04 P04_c01.jpg scan_box=875,357,1100,616 size=608x700 on=page.jpg
2026-12-03 15:17:09 UTC  CROP  P05 P05_c01.jpg scan_box=1146,369,1260,476 size=700x657 on=page.jpg
2026-12-03 15:17:09 UTC  CROP  P07 P07_c01.jpg scan_box=1165,460,1512,658 size=700x399 on=page.jpg
2026-12-03 15:17:09 UTC  CROP  P09 P09_c01.jpg scan_box=228,544,377,654 size=700x517 on=page.jpg
2026-12-03 15:17:10 UTC  CROP  P10 P10_c01.jpg scan_box=426,525,678,788 size=671x700 on=page.jpg
2026-12-03 15:17:10 UTC  CROP  P11 P11_c01.jpg scan_box=552,566,697,689 size=700x594 on=page.jpg
2026-12-03 15:17:10 UTC  CROP  P12 P12_c01.jpg scan_box=864,624,990,750 size=700x700 on=page.jpg
2026-12-03 15:17:10 UTC  CROP  P14 P14_c01.jpg scan_box=1172,673,1443,906 size=700x602 on=page.jpg
2026-12-03 15:17:11 UTC  CROP  P16 P16_c01.jpg scan_box=894,757,1161,906 size=700x391 on=page.jpg
2026-12-03 15:17:11 UTC  CROP  P17 P17_c01.jpg scan_box=194,829,385,947 size=700x432 on=page.jpg
2026-12-03 15:17:11 UTC  CROP  P18 P18_c01.jpg scan_box=422,825,548,940 size=700x639 on=page.jpg
2026-12-03 15:17:11 UTC  CROP  P19 P19_c01.jpg scan_box=190,928,446,1092 size=700x448 on=page.jpg
2026-12-03 15:17:12 UTC  CROP  P20 P20_c01.jpg scan_box=544,909,811,1100 size=700x501 on=page.jpg
2026-12-03 15:17:12 UTC  CROP  P21 P21_c01.jpg scan_box=399,1111,948,1282 size=700x218 on=page.jpg
2026-12-03 15:18:01 UTC  CROP  P21 P21_c02.jpg scan_box=818,1114,1367,1286 size=700x219 on=page.jpg
2026-12-03 15:18:01 UTC  CROP  P22 P22_c01.jpg scan_box=1397,1175,1538,1305 size=700x645 on=page.jpg
2026-12-03 15:18:01 UTC  CROP  P23 P23_c01.jpg scan_box=441,1286,826,1419 size=700x242 on=page.jpg
2026-12-03 15:18:02 UTC  CROP  P24 P24_c01.jpg scan_box=453,1362,1097,1594 size=700x252 on=page.jpg
2026-12-03 15:18:02 UTC  CROP  P24 P24_c02.jpg scan_box=1028,1308,1645,1476 size=700x191 on=page.jpg
2026-12-03 15:18:02 UTC  CROP  P25 P25_c01.jpg scan_box=1168,1480,1645,1617 size=700x201 on=page.jpg
2026-12-03 15:18:03 UTC  CROP  P27 P27_c01.jpg scan_box=445,1586,883,1720 size=700x214 on=page.jpg
2026-12-03 15:18:03 UTC  CROP  P28 P28_c01.jpg scan_box=350,1700,990,1838 size=700x151 on=page.jpg
2026-12-03 15:18:03 UTC  CROP  P29 P29_c01.jpg scan_box=357,1704,1040,1838 size=700x137 on=page.jpg
2026-12-03 15:18:03 UTC  CROP  P30 P30_c01.jpg scan_box=1119,1617,1378,1792 size=700x473 on=page.jpg
2026-12-03 15:18:04 UTC  CROP  P32 P32_c01.jpg scan_box=1484,1659,1573,1709 size=700x393
2026-12-03 15:18:04 UTC  CROP  P33 P33_c01.jpg scan_box=1393,1697,1658,1752 size=700x145
2026-12-03 15:18:04 UTC  CROP  P35 P35_c01.jpg scan_box=1328,1765,1645,1914 size=700x329 on=page.jpg
2026-12-03 15:18:05 UTC  CROP  P36 P36_c01.jpg scan_box=7,1620,293,2119 size=401x700 on=page.jpg
2026-12-03 15:18:05 UTC  CROP  P37 P37_c01.jpg scan_box=95,1769,228,2112 size=271x700 on=page.jpg
2026-12-03 15:18:05 UTC  CROP  P38 P38_c01.jpg scan_box=1035,1868,1664,2024 size=700x174 on=page.jpg
2026-12-03 15:19:46 UTC  CROP  P21 P21_c03.jpg scan_box=491,1168,602,1275 size=700x675 on=page.jpg
2026-12-03 15:19:46 UTC  CROP  P38 P38_c02.jpg scan_box=1267,1902,1618,2017 size=700x229 on=page.jpg
2026-12-03 15:19:46 UTC  CROP  X01 X01_c01.jpg scan_box=624,11,849,514 size=313x700 on=page.jpg
2026-12-03 15:20:39 UTC  READINGS  places=31 letters=62 seen_sha256=873f9428024f3eddcb70b0f17e77629a5a8191721f49006af76470e1ff4ae8c0
2026-12-03 15:23:11 UTC  CROP  P01 P01_c02.jpg scan_box=658,15,849,171 size=700x572 on=page.jpg
2026-12-03 15:23:11 UTC  CROP  P10 P10_c02.jpg scan_box=232,547,377,639 size=700x444 on=page.jpg
2026-12-03 15:23:11 UTC  CROP  P24 P24_c03.jpg scan_box=1218,1362,1371,1499 size=700x627 on=page.jpg
2026-12-03 15:27:05 UTC  APPLY  places=31 changed=10 page_sha256=d75cb03ce64b472b7b37f3ae4c121c3b6beb64e26d699f294d783178e1fad768 answers_sha256=08c7d92fa02030ca4f1a192b7cbd97a102be356cdb08e56ddd38d8761f1dba73 unknown_commands=0
2026-12-03 15:27:05 UTC  DONE  all conditions hold
2026-12-03 15:27:41 UTC  DONE  all conditions hold
```
