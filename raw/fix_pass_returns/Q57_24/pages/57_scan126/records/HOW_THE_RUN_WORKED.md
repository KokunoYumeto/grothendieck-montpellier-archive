# How the run worked: Q57_24_57_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_24_57_126

Page: cote 57, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 1 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:15:18 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=42
2026-12-03 14:16:10 UTC  CROP  P02 P02_c01.jpg scan_box=887,109,1154,176 size=700x176
2026-12-03 14:16:10 UTC  CROP  P03 P03_c01.jpg scan_box=326,20,737,105 size=700x145
2026-12-03 14:16:10 UTC  CROP  P03 P03_c02.jpg scan_box=737,19,1207,108 size=700x133
2026-12-03 14:16:11 UTC  CROP  P03 P03_c03.jpg scan_box=1184,23,1670,141 size=700x170
2026-12-03 14:16:11 UTC  CROP  P06 P06_c01.jpg scan_box=1209,165,1688,266 size=700x148
2026-12-03 14:16:11 UTC  CROP  P12 P12_c01.jpg scan_box=173,553,440,663 size=700x288 on=G02
2026-12-03 14:16:11 UTC  CROP  P14 P14_c01.jpg scan_box=657,558,1203,646 size=700x113
2026-12-03 14:16:11 UTC  CROP  P14 P14_c02.jpg scan_box=222,632,778,732 size=700x126
2026-12-03 14:16:11 UTC  CROP  P15 P15_c01.jpg scan_box=426,736,553,823 size=700x480
2026-12-03 14:16:12 UTC  CROP  P16 P16_c01.jpg scan_box=567,741,618,810 size=517x700
2026-12-03 14:16:12 UTC  CROP  P17 P17_c01.jpg scan_box=644,731,710,823 size=502x700
2026-12-03 14:16:12 UTC  CROP  P18 P18_c01.jpg scan_box=702,737,789,817 size=700x644
2026-12-03 14:16:12 UTC  CROP  P19 P19_c01.jpg scan_box=789,743,862,823 size=639x700
2026-12-03 14:16:12 UTC  CROP  P20 P20_c01.jpg scan_box=858,703,1162,820 size=700x269
2026-12-03 14:16:12 UTC  CROP  P21 P21_c01.jpg scan_box=1198,761,1393,837 size=700x273
2026-12-03 14:16:12 UTC  CROP  P22 P22_c01.jpg scan_box=1362,704,1669,833 size=700x294
2026-12-03 14:16:13 UTC  CROP  P23 P23_c01.jpg scan_box=241,812,1030,924 size=700x99
2026-12-03 14:16:13 UTC  CROP  P27 P27_c01.jpg scan_box=292,1006,630,1083 size=700x159
2026-12-03 14:16:13 UTC  CROP  P27 P27_c02.jpg scan_box=677,1009,1206,1075 size=700x87
2026-12-03 14:16:13 UTC  CROP  P29 P29_c01.jpg scan_box=308,1173,670,1269 size=700x186
2026-12-03 14:16:13 UTC  CROP  P30 P30_c01.jpg scan_box=451,1246,739,1340 size=700x228
2026-12-03 14:16:13 UTC  CROP  P31 P31_c01.jpg scan_box=796,1348,1257,1429 size=700x123
2026-12-03 14:16:14 UTC  CROP  P32 P32_c01.jpg scan_box=496,1520,646,1599 size=700x369
2026-12-03 14:16:14 UTC  CROP  P34 P34_c01.jpg scan_box=1125,1518,1641,1570 size=700x71
2026-12-03 14:16:14 UTC  CROP  P36 P36_c01.jpg scan_box=991,1550,1307,1754 size=700x452
2026-12-03 14:16:14 UTC  CROP  P37 P37_c01.jpg scan_box=1157,1641,1489,1767 size=700x266
2026-12-03 14:16:14 UTC  CROP  P40 P40_c01.jpg scan_box=824,1862,1278,1967 size=700x162
2026-12-03 14:16:14 UTC  CROP  P42 P42_c01.jpg scan_box=1281,1961,1653,2060 size=700x186
2026-12-03 14:16:14 UTC  CROP  P43 P43_c01.jpg scan_box=22,30,211,348 size=416x700 on=page.jpg
2026-12-03 14:17:10 UTC  CROP  P14 P14_c03.jpg scan_box=703,608,1582,716 size=700x86
2026-12-03 14:17:10 UTC  CROP  P12 P12_c02.jpg scan_box=1604,515,1674,623 size=454x700 on=G02
2026-12-03 14:18:31 UTC  READINGS  places=25 letters=50 seen_sha256=525d43b79d5de48ecbce9884b70ee94eab1655ab122c75e39aabc78ef38c505d
2026-12-03 14:21:12 UTC  CROP-REFUSED  P43 used=31 cap=31
2026-12-03 14:21:46 UTC  CROP  X03 X03_c01.jpg scan_box=491,899,887,978 size=700x140 on=G03
2026-12-03 14:21:46 UTC  CROP  X04 X04_c01.jpg scan_box=1044,900,1469,982 size=700x135 on=G03
2026-12-03 14:24:00 UTC  APPLY  places=25 changed=20 page_sha256=9dd484fd9520cf696fb5241a4e949a52d38a54df36df094a4275d688dbac9fe9 answers_sha256=e34225d82e7f85e73e6287c90621384299644c86b718322e0d77a3039b1fe8ff unknown_commands=0
2026-12-03 14:24:01 UTC  DONE-NOT-YET  2 missing
2026-12-03 14:24:08 UTC  CROP  X01 X01_c01.jpg scan_box=422,250,534,313 size=700x394 on=G01
2026-12-03 14:24:08 UTC  CROP  X02 X02_c01.jpg scan_box=523,1995,633,2051 size=700x356 on=G05
2026-12-03 14:24:16 UTC  APPLY  places=25 changed=20 page_sha256=9dd484fd9520cf696fb5241a4e949a52d38a54df36df094a4275d688dbac9fe9 answers_sha256=e34225d82e7f85e73e6287c90621384299644c86b718322e0d77a3039b1fe8ff unknown_commands=0
2026-12-03 14:24:16 UTC  DONE  all conditions hold
```
