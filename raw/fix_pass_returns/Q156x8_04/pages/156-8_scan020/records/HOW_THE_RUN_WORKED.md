# How the run worked: Q156x8_04_156-8_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_04_156-8_020

Page: cote 156-8, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 10:32:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 25 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |
| kept, without a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 10:24:47 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=43
2026-12-03 10:26:15 UTC  CROP  P02 P02_c01.jpg scan_box=933,83,1015,152 size=700x589
2026-12-03 10:26:15 UTC  CROP  P03 P03_c01.jpg scan_box=1255,72,1372,172 size=700x598
2026-12-03 10:26:15 UTC  CROP  P04 P04_c01.jpg scan_box=386,137,940,221 size=700x106
2026-12-03 10:26:15 UTC  CROP  P05 P05_c01.jpg scan_box=506,230,598,294 size=700x487
2026-12-03 10:26:15 UTC  CROP  P06 P06_c01.jpg scan_box=625,225,720,294 size=700x508
2026-12-03 10:26:15 UTC  CROP  P07 P07_c01.jpg scan_box=1299,234,1367,308 size=643x700
2026-12-03 10:26:16 UTC  CROP  P08 P08_c01.jpg scan_box=1394,238,1542,307 size=700x326
2026-12-03 10:26:16 UTC  CROP  P09 P09_c01.jpg scan_box=540,301,859,372 size=700x156
2026-12-03 10:26:16 UTC  CROP  P16 P16_c01.jpg scan_box=1163,685,1301,789 size=700x528
2026-12-03 10:26:16 UTC  CROP  P17 P17_c01.jpg scan_box=801,761,977,850 size=700x354
2026-12-03 10:26:16 UTC  CROP  P20 P20_c01.jpg scan_box=1183,896,1459,982 size=700x218
2026-12-03 10:26:16 UTC  CROP  P21 P21_c01.jpg scan_box=327,1027,567,1132 size=700x306
2026-12-03 10:26:16 UTC  CROP  P22 P22_c01.jpg scan_box=928,978,1620,1116 size=700x140
2026-12-03 10:26:16 UTC  CROP  P23 P23_c01.jpg scan_box=977,1068,1202,1157 size=700x277
2026-12-03 10:26:17 UTC  CROP  P24 P24_c01.jpg scan_box=316,1170,473,1269 size=700x441
2026-12-03 10:26:17 UTC  CROP  P25 P25_c01.jpg scan_box=513,1170,687,1259 size=700x358
2026-12-03 10:26:17 UTC  CROP  P27 P27_c01.jpg scan_box=659,1310,797,1400 size=700x457
2026-12-03 10:26:17 UTC  CROP  P33 P33_c01.jpg scan_box=1507,1664,1614,1750 size=700x563
2026-12-03 10:26:17 UTC  CROP  P34 P34_c01.jpg scan_box=1435,1776,1534,1839 size=700x445
2026-12-03 10:26:17 UTC  CROP  P36 P36_c01.jpg scan_box=453,1945,684,2024 size=700x239
2026-12-03 10:26:17 UTC  CROP  P37 P37_c01.jpg scan_box=1221,1909,1320,1978 size=700x488
2026-12-03 10:26:18 UTC  CROP  P38 P38_c01.jpg scan_box=1412,1960,1640,2043 size=700x255
2026-12-03 10:26:18 UTC  CROP  P39 P39_c01.jpg scan_box=371,2085,489,2169 size=700x498
2026-12-03 10:26:18 UTC  CROP  P41 P41_c01.jpg scan_box=833,2119,1020,2208 size=700x333
2026-12-03 10:26:18 UTC  CROP  P43 P43_c01.jpg scan_box=437,2266,754,2343 size=700x170
2026-12-03 10:26:18 UTC  CROP  P44 P44_c01.jpg scan_box=164,2011,415,2209 size=700x552
2026-12-03 10:27:39 UTC  READINGS  places=37 letters=72 seen_sha256=f0e4b35622722d5fbed58f466f7967c96d4b63b761e7c66b280e8adcc717bc13
2026-12-03 10:29:25 UTC  CROP  P41 P41_c02.jpg scan_box=1096,2122,1291,2194 size=700x258
2026-12-03 10:29:25 UTC  CROP  P37 P37_c02.jpg scan_box=1058,1904,1542,2003 size=700x143
2026-12-03 10:29:25 UTC  CROP  P42 P42_c01.jpg scan_box=793,2194,975,2264 size=700x269
2026-12-03 10:32:00 UTC  APPLY  places=37 changed=15 page_sha256=ccafb880b6e908bbf60e26a450939fb1cbaa678f46cf61a564a30436a9605e88 answers_sha256=19b41c3a5134234b2f936d661c5b9caaa4ab54f25e9115505ec92f661ed41493 unknown_commands=0
2026-12-03 10:32:00 UTC  DONE  all conditions hold
```
