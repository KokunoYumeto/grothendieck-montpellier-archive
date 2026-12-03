# How the run worked: Q156x8_02_156-8_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_02_156-8_010

Page: cote 156-8, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 49 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

49 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 12 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 36 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| changed, without a close-up | 2 |
| kept, on a close-up | 22 |
| kept, without a close-up | 5 |

Changed without a close-up: P35 (none (G04 x0.75)), P48 (none (G05 x0.69)).

## The log

```
2026-12-03 08:37:38 UTC  PLACES  places=49 pictures=6 his=0 placed_by_map=60
2026-12-03 08:39:10 UTC  CROP  P01 P01_c01.jpg scan_box=640,31,751,102 size=700x448
2026-12-03 08:39:11 UTC  CROP  P02 P02_c01.jpg scan_box=922,168,1004,229 size=700x521
2026-12-03 08:39:11 UTC  CROP  P03 P03_c01.jpg scan_box=886,228,1026,302 size=700x370
2026-12-03 08:39:11 UTC  CROP  P04 P04_c01.jpg scan_box=707,303,875,362 size=700x246
2026-12-03 08:39:11 UTC  CROP  P05 P05_c01.jpg scan_box=667,377,848,451 size=700x286
2026-12-03 08:39:11 UTC  CROP  P06 P06_c01.jpg scan_box=1437,433,1558,503 size=700x405
2026-12-03 08:39:11 UTC  CROP  P07 P07_c01.jpg scan_box=604,523,896,592 size=700x165
2026-12-03 08:39:11 UTC  CROP  P08 P08_c01.jpg scan_box=443,584,544,658 size=700x513
2026-12-03 08:39:11 UTC  CROP  P09 P09_c01.jpg scan_box=548,593,704,655 size=700x278
2026-12-03 08:39:12 UTC  CROP  P10 P10_c01.jpg scan_box=729,587,891,652 size=700x281
2026-12-03 08:39:12 UTC  CROP  P11 P11_c01.jpg scan_box=1332,576,1504,648 size=700x293
2026-12-03 08:39:12 UTC  CROP  P12 P12_c01.jpg scan_box=387,697,441,763 size=573x700 on=G03
2026-12-03 08:39:12 UTC  CROP  P13 P13_c01.jpg scan_box=528,698,665,756 size=700x296 on=G03
2026-12-03 08:39:12 UTC  CROP  P16 P16_c01.jpg scan_box=1447,749,1637,816 size=700x247
2026-12-03 08:39:12 UTC  CROP  P17 P17_c01.jpg scan_box=558,845,791,928 size=700x249
2026-12-03 08:39:12 UTC  CROP  P19 P19_c01.jpg scan_box=1114,819,1206,887 size=700x517
2026-12-03 08:39:13 UTC  CROP  P22 P22_c01.jpg scan_box=1204,811,1631,892 size=700x133
2026-12-03 08:39:51 UTC  CROP  P25 P25_c01.jpg scan_box=1268,964,1339,1014 size=700x493
2026-12-03 08:39:51 UTC  CROP  P32 P32_c01.jpg scan_box=270,1194,441,1268 size=700x303
2026-12-03 08:39:51 UTC  CROP  P33 P33_c01.jpg scan_box=707,1183,776,1244 size=700x619
2026-12-03 08:39:51 UTC  CROP  P34 P34_c01.jpg scan_box=991,1152,1223,1234 size=700x247
2026-12-03 08:39:51 UTC  CROP  P36 P36_c01.jpg scan_box=1514,1140,1658,1211 size=700x345
2026-12-03 08:39:52 UTC  CROP  P37 P37_c01.jpg scan_box=992,1254,1193,1336 size=700x286
2026-12-03 08:39:52 UTC  CROP  P38 P38_c01.jpg scan_box=648,1378,755,1453 size=700x491
2026-12-03 08:39:52 UTC  CROP  P39 P39_c01.jpg scan_box=834,1368,978,1449 size=700x394
2026-12-03 08:39:52 UTC  CROP  P40 P40_c01.jpg scan_box=1344,1348,1421,1420 size=700x655
2026-12-03 08:39:52 UTC  CROP  P42 P42_c01.jpg scan_box=1510,1437,1666,1517 size=700x359
2026-12-03 08:39:52 UTC  CROP  P43 P43_c01.jpg scan_box=565,1541,739,1623 size=700x330
2026-12-03 08:39:53 UTC  CROP  P44 P44_c01.jpg scan_box=446,1618,1230,1699 size=700x72
2026-12-03 08:39:53 UTC  CROP  P45 P45_c01.jpg scan_box=280,1703,410,1771 size=700x366
2026-12-03 08:39:53 UTC  CROP  P49 P49_c01.jpg scan_box=964,1663,1255,1750 size=700x209
2026-12-03 08:39:53 UTC  CROP  P50 P50_c01.jpg scan_box=1499,1671,1573,1735 size=700x605
2026-12-03 08:39:53 UTC  CROP  P51 P51_c01.jpg scan_box=401,1770,559,1838 size=700x301
2026-12-03 08:39:53 UTC  CROP  P53 P53_c01.jpg scan_box=1341,1719,1516,1782 size=700x252
2026-12-03 08:40:26 UTC  CROP  P54 P54_c01.jpg scan_box=1467,1827,1610,1891 size=700x313
2026-12-03 08:40:26 UTC  CROP  P55 P55_c01.jpg scan_box=563,1924,901,2016 size=700x191
2026-12-03 08:40:26 UTC  CROP  P56 P56_c01.jpg scan_box=1239,1943,1655,2049 size=700x178
2026-12-03 08:40:27 UTC  CROP  P57 P57_c01.jpg scan_box=905,2239,970,2301 size=700x668
2026-12-03 08:40:27 UTC  CROP  P58 P58_c01.jpg scan_box=1239,2228,1280,2281 size=542x700
2026-12-03 08:40:27 UTC  CROP  P62 P62_c01.jpg scan_box=16,995,336,1539 size=412x700 on=page.jpg
2026-12-03 08:40:27 UTC  CROP  P63 P63_c01.jpg scan_box=16,1395,324,1847 size=477x700 on=page.jpg
2026-12-03 08:41:17 UTC  CROP  P63 P63_c02.jpg scan_box=16,1607,352,2019 size=571x700 on=page.jpg
2026-12-03 08:42:19 UTC  READINGS  places=49 letters=94 seen_sha256=66cf0672d06f198e7eb51e0c3ee33290a8301d14dcf349a1ede4854defe62a33
2026-12-03 08:43:41 UTC  CROP  P02 P02_c02.jpg scan_box=817,165,1297,230 size=700x95
2026-12-03 08:43:41 UTC  CROP  P22 P22_c02.jpg scan_box=1509,817,1568,859 size=700x498
2026-12-03 08:43:41 UTC  CROP  P41 P41_c01.jpg scan_box=533,1479,781,1558 size=700x223
2026-12-03 08:43:42 UTC  CROP  P56 P56_c02.jpg scan_box=954,1976,1177,2068 size=700x289
2026-12-03 08:43:42 UTC  CROP  P63 P63_c03.jpg scan_box=1285,1887,1622,1964 size=700x160 on=G05
2026-12-03 08:46:27 UTC  CROP  X01 X01_c01.jpg scan_box=1467,1665,1561,1731 size=700x491 on=G05
2026-12-03 08:48:31 UTC  APPLY  places=49 changed=23 page_sha256=896eaa8aa49967042cb5910704cae1a17819d7a86ac31cebcced1d4dc0b01842 answers_sha256=ce58411242ec2b2b70c28f303e998c60fa4b59722832399748ff5c37ba52378f unknown_commands=0
2026-12-03 08:48:32 UTC  DONE  all conditions hold
2026-12-03 08:48:52 UTC  APPLY  places=49 changed=23 page_sha256=896eaa8aa49967042cb5910704cae1a17819d7a86ac31cebcced1d4dc0b01842 answers_sha256=c06f32c1d7edb7345cf893dff94d93c507abe2310039eae9e7621de9be5e0c83 unknown_commands=0
2026-12-03 08:48:52 UTC  DONE  all conditions hold
```
