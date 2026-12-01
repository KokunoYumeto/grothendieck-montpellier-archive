# How the run worked: FIXA70_83_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_138

Page: cote 83, scan 138. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:27:12 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=15
2026-12-01 15:27:35 UTC  CROP  P01 P01_c01.jpg scan_box=509,207,783,342 size=700x345
2026-12-01 15:27:35 UTC  CROP  P01 P01_c02.jpg scan_box=830,138,944,250 size=700x688
2026-12-01 15:27:35 UTC  CROP  P01 P01_c03.jpg scan_box=762,247,924,313 size=700x285
2026-12-01 15:27:35 UTC  CROP  P01 P01_c04.jpg scan_box=935,217,1245,313 size=700x217
2026-12-01 15:27:35 UTC  CROP  P01 P01_c05.jpg scan_box=529,326,779,477 size=700x423
2026-12-01 15:27:35 UTC  CROP  P02 P02_c01.jpg scan_box=1485,477,1609,578 size=700x570
2026-12-01 15:27:35 UTC  CROP  P04 P04_c01.jpg scan_box=254,1004,328,1131 size=408x700
2026-12-01 15:27:35 UTC  CROP  P05 P05_c01.jpg scan_box=825,1024,966,1091 size=700x333
2026-12-01 15:27:35 UTC  CROP  P07 P07_c01.jpg scan_box=732,1114,814,1194 size=700x683
2026-12-01 15:27:35 UTC  CROP  P08 P08_c01.jpg scan_box=849,1068,1665,1166 size=700x84
2026-12-01 15:27:35 UTC  CROP  P08 P08_c02.jpg scan_box=254,1113,403,1204 size=700x428
2026-12-01 15:27:35 UTC  CROP  P10 P10_c01.jpg scan_box=572,1272,1098,1436 size=700x218
2026-12-01 15:27:35 UTC  CROP  P12 P12_c01.jpg scan_box=663,1504,1162,1587 size=700x116
2026-12-01 15:27:35 UTC  CROP  P12 P12_c02.jpg scan_box=1168,1471,1368,1551 size=700x280
2026-12-01 15:27:35 UTC  CROP  P13 P13_c01.jpg scan_box=503,1635,656,1705 size=700x320
2026-12-01 15:27:35 UTC  CROP  P14 P14_c01.jpg scan_box=700,1707,883,1780 size=700x279
2026-12-01 15:27:35 UTC  CROP  P16 P16_c01.jpg scan_box=1360,1655,1452,1757 size=631x700
2026-12-01 15:27:36 UTC  CROP  P17 P17_c01.jpg scan_box=626,1766,1123,1926 size=700x225
2026-12-01 15:27:36 UTC  CROP  P19 P19_c01.jpg scan_box=823,1925,1024,2029 size=700x362
2026-12-01 15:27:36 UTC  CROP  P21 P21_c01.jpg scan_box=522,2119,830,2234 size=700x261
2026-12-01 15:27:36 UTC  CROP  P21 P21_c02.jpg scan_box=863,2119,1165,2227 size=700x250
2026-12-01 15:27:36 UTC  CROP  P23 P23_c01.jpg scan_box=583,2266,1153,2355 size=700x109
2026-12-01 15:27:36 UTC  CROP  P23 P23_c02.jpg scan_box=1293,2279,1650,2352 size=700x143
2026-12-01 15:27:36 UTC  CROP  P24 P24_c01.jpg scan_box=33,1164,234,1423 size=543x700
2026-12-01 15:27:57 UTC  CROP  P08 P08_c03.jpg scan_box=871,1054,1198,1161 size=700x229
2026-12-01 15:27:57 UTC  CROP  P08 P08_c04.jpg scan_box=1199,1061,1476,1152 size=700x230
2026-12-01 15:27:57 UTC  CROP  P08 P08_c05.jpg scan_box=1440,1064,1666,1147 size=700x257
2026-12-01 15:27:57 UTC  CROP  P23 P23_c03.jpg scan_box=656,2257,778,2341 size=700x482
2026-12-01 15:27:57 UTC  CROP  P23 P23_c04.jpg scan_box=1420,2275,1660,2358 size=700x242
2026-12-01 15:27:57 UTC  CROP  P04 P04_c02.jpg scan_box=248,999,332,1131 size=445x700 on=page
2026-12-01 15:27:57 UTC  CROP  P24 P24_c02.jpg scan_box=20,1127,272,1435 size=573x700 on=page
2026-12-01 15:27:57 UTC  CROP  P01 P01_c06.jpg scan_box=558,334,738,382 size=700x187
2026-12-01 15:27:57 UTC  CROP  P01 P01_c07.jpg scan_box=678,216,771,308 size=700x692
2026-12-01 15:27:58 UTC  CROP  P17 P17_c02.jpg scan_box=580,1766,1263,1871 size=700x108
2026-12-01 15:27:58 UTC  CROP  P21 P21_c03.jpg scan_box=593,2141,651,2214 size=556x700
2026-12-01 15:28:55 UTC  READINGS  places=16 letters=27 seen_sha256=d281199f4cc9f050139d67bd875667c2b7343a5f5c60137f8b16b7bd2fd8c3d2
2026-12-01 15:29:12 UTC  CROP  P24 P24_c03.jpg scan_box=20,995,556,1439 size=700x580 on=page
2026-12-01 15:29:12 UTC  CROP  P24 P24_c04.jpg scan_box=28,1135,360,1435 size=700x633 on=page
2026-12-01 15:29:12 UTC  CROP  P23 P23_c05.jpg scan_box=1480,2267,1647,2350 size=700x348
2026-12-01 15:29:12 UTC  CROP  P23 P23_c06.jpg scan_box=1503,2267,1564,2339 size=593x700
2026-12-01 15:29:12 UTC  CROP  P01 P01_c08.jpg scan_box=839,144,926,241 size=628x700
2026-12-01 15:29:12 UTC  CROP  P17 P17_c03.jpg scan_box=705,1758,1003,1852 size=700x221
2026-12-01 15:29:12 UTC  CROP  P19 P19_c02.jpg scan_box=900,1933,1023,2029 size=700x546
2026-12-01 15:29:13 UTC  CROP  P21 P21_c04.jpg scan_box=661,2144,733,2209 size=700x632
2026-12-01 15:30:14 UTC  CROP  P08 P08_c06.jpg scan_box=1420,1049,1585,1130 size=700x344
2026-12-01 15:30:14 UTC  CROP  P01 P01_c09.jpg scan_box=687,234,746,274 size=700x475
2026-12-01 15:30:14 UTC  CROP  P24 P24_c05.jpg scan_box=28,1254,160,1387 size=695x700 on=page
2026-12-01 15:30:14 UTC  CROP  P23 P23_c07.jpg scan_box=1515,2269,1605,2353 size=700x653
2026-12-01 15:30:14 UTC  CROP  P17 P17_c04.jpg scan_box=1182,1758,1262,1833 size=700x656
2026-12-01 15:31:58 UTC  APPLY  places=16 changed=9 page_sha256=4d6094e8e16f8ee58c4e5eb90eef37cd62c590629ab8e5719721d7740d4fa415 answers_sha256=cb16e8635dbf54099633e6d5a195c21bc35bd3adf6aa9bca78b72d98f42afeb4 unknown_commands=0
2026-12-01 15:31:59 UTC  DONE  all conditions hold
2026-12-01 15:43:52 UTC  DONE  all conditions hold
```
