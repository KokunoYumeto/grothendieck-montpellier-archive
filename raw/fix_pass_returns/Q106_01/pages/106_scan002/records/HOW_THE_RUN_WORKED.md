# How the run worked: Q106_01_106_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_01_106_002

Page: cote 106, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 53 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 12 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 34 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 26 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:18:25 UTC  PLACES  places=47 pictures=6 his=0 placed_by_map=48
2026-12-02 08:20:07 UTC  CROP  P01 P01_c01.jpg scan_box=475,97,733,210 size=700x307
2026-12-02 08:20:07 UTC  CROP  P02 P02_c01.jpg scan_box=1413,98,1657,167 size=700x198
2026-12-02 08:20:08 UTC  CROP  P03 P03_c01.jpg scan_box=1768,97,1953,193 size=700x363
2026-12-02 08:20:08 UTC  CROP  P04 P04_c01.jpg scan_box=1926,106,2235,201 size=700x215
2026-12-02 08:20:08 UTC  CROP  P05 P05_c01.jpg scan_box=1152,161,1604,227 size=700x102
2026-12-02 08:20:08 UTC  CROP  P05 P05_c02.jpg scan_box=1578,158,2063,220 size=700x89
2026-12-02 08:20:09 UTC  CROP  P06 P06_c01.jpg scan_box=806,187,1101,305 size=700x280
2026-12-02 08:20:09 UTC  CROP  P07 P07_c01.jpg scan_box=309,289,511,414 size=700x433
2026-12-02 08:20:09 UTC  CROP  P09 P09_c01.jpg scan_box=1695,534,1933,663 size=700x379
2026-12-02 08:20:09 UTC  CROP  P13 P13_c01.jpg scan_box=677,861,960,987 size=700x312
2026-12-02 08:20:09 UTC  CROP  P14 P14_c01.jpg scan_box=571,990,771,1104 size=700x399
2026-12-02 08:20:10 UTC  CROP  P15 P15_c01.jpg scan_box=599,1106,968,1323 size=700x412
2026-12-02 08:20:10 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1040,1680,1252 size=700x454
2026-12-02 08:20:10 UTC  CROP  P17 P17_c01.jpg scan_box=791,1377,1266,1635 size=700x380
2026-12-02 08:20:10 UTC  CROP  P18 P18_c01.jpg scan_box=1774,1332,1913,1460 size=700x645
2026-12-02 08:20:10 UTC  CROP  P19 P19_c01.jpg scan_box=1886,1333,2200,1469 size=700x303
2026-12-02 08:20:10 UTC  CROP  P21 P21_c01.jpg scan_box=1926,1451,2194,1545 size=700x246
2026-12-02 08:20:11 UTC  CROP  P23 P23_c01.jpg scan_box=837,1636,1351,1781 size=700x197
2026-12-02 08:20:37 UTC  CROP  P20 P20_c01.jpg scan_box=1562,1458,1755,1547 size=700x323 on=G03
2026-12-02 08:20:38 UTC  CROP  P22 P22_c01.jpg scan_box=592,1606,753,1719 size=700x491
2026-12-02 08:20:38 UTC  CROP  P25 P25_c01.jpg scan_box=1464,1778,1729,1889 size=700x293
2026-12-02 08:20:38 UTC  CROP  P26 P26_c01.jpg scan_box=991,1871,1193,2067 size=700x679
2026-12-02 08:20:38 UTC  CROP  P27 P27_c01.jpg scan_box=1283,1874,1824,1977 size=700x133
2026-12-02 08:20:38 UTC  CROP  P29 P29_c01.jpg scan_box=530,2060,754,2169 size=700x341
2026-12-02 08:20:39 UTC  CROP  P30 P30_c01.jpg scan_box=783,2071,937,2149 size=700x355
2026-12-02 08:20:39 UTC  CROP  P31 P31_c01.jpg scan_box=935,2052,1105,2148 size=700x395
2026-12-02 08:20:39 UTC  CROP  P32 P32_c01.jpg scan_box=1178,2055,1597,2130 size=700x125
2026-12-02 08:20:40 UTC  CROP  P33 P33_c01.jpg scan_box=233,2196,409,2311 size=700x457
2026-12-02 08:20:40 UTC  CROP  P34 P34_c01.jpg scan_box=546,2178,674,2277 size=700x541
2026-12-02 08:20:40 UTC  CROP  P35 P35_c01.jpg scan_box=683,2163,1096,2311 size=700x251
2026-12-02 08:20:40 UTC  CROP  P36 P36_c01.jpg scan_box=1169,2129,1705,2272 size=700x187
2026-12-02 08:20:41 UTC  CROP  P39 P39_c01.jpg scan_box=804,2271,967,2365 size=700x404
2026-12-02 08:20:41 UTC  CROP  P40 P40_c01.jpg scan_box=1249,2257,1364,2343 size=700x523
2026-12-02 08:20:41 UTC  CROP  P41 P41_c01.jpg scan_box=303,2428,662,2580 size=700x296
2026-12-02 08:20:41 UTC  CROP  P42 P42_c01.jpg scan_box=738,2354,1164,2615 size=700x429
2026-12-02 08:20:42 UTC  CROP  P43 P43_c01.jpg scan_box=1693,2303,2054,2428 size=700x242
2026-12-02 08:20:42 UTC  CROP  P44 P44_c01.jpg scan_box=1614,2408,1707,2514 size=614x700
2026-12-02 08:20:42 UTC  CROP  P45 P45_c01.jpg scan_box=1620,2489,1874,2600 size=700x306
2026-12-02 08:20:42 UTC  CROP  P46 P46_c01.jpg scan_box=697,2695,1154,2822 size=700x195
2026-12-02 08:20:43 UTC  CROP  P49 P49_c01.jpg scan_box=15,62,323,577 size=419x700 on=page.jpg
2026-12-02 08:20:43 UTC  CROP  P51 P51_c01.jpg scan_box=10,2782,208,2938 size=700x552 on=page.jpg
2026-12-02 08:21:39 UTC  CROP  P08 P08_c01.jpg scan_box=574,390,1017,527 size=700x216
2026-12-02 08:21:40 UTC  CROP  P10 P10_c01.jpg scan_box=1634,644,1817,707 size=700x241
2026-12-02 08:21:40 UTC  CROP  P11 P11_c01.jpg scan_box=1997,628,2137,710 size=700x410
2026-12-02 08:21:40 UTC  CROP  P12 P12_c01.jpg scan_box=782,779,1034,859 size=700x222
2026-12-02 08:21:40 UTC  CROP  P24 P24_c01.jpg scan_box=1201,1803,1332,1873 size=700x374
2026-12-02 08:21:40 UTC  CROP  P32 P32_c02.jpg scan_box=1548,2031,2055,2138 size=700x148
2026-12-02 08:21:41 UTC  CROP  P23 P23_c02.jpg scan_box=1627,1657,2047,1799 size=700x237
2026-12-02 08:21:41 UTC  CROP  X01 X01_c01.jpg scan_box=226,2068,369,2162 size=700x460 on=G04
2026-12-02 08:21:41 UTC  CROP  P47 P47_c01.jpg scan_box=1232,2722,1337,2816 size=700x627
2026-12-02 08:22:04 UTC  CROP  P24 P24_c02.jpg scan_box=1064,1798,1187,1875 size=700x438
2026-12-02 08:22:04 UTC  CROP  P13 P13_c02.jpg scan_box=1229,852,1628,979 size=700x223
2026-12-02 08:22:04 UTC  CROP  P19 P19_c02.jpg scan_box=1412,1465,1631,1572 size=700x342
2026-12-02 08:23:12 UTC  READINGS  places=47 letters=92 seen_sha256=4d8a06bef26e5089ae9e1811b538974991457294ee857af84ca4726b3e6921b3
2026-12-02 08:24:09 UTC  CROP  P09 P09_c02.jpg scan_box=546,583,671,692 size=700x610
2026-12-02 08:24:10 UTC  CROP  X02 X02_c01.jpg scan_box=627,2795,878,2885 size=700x251 on=G05
2026-12-02 08:25:19 UTC  CROP  X02 X02_c02.jpg scan_box=1771,100,1951,178 size=700x303 on=G01
2026-12-02 08:27:27 UTC  APPLY  places=47 changed=20 page_sha256=5a87d4b3d8d259e952baa7c3f19c897526230135098591ffc1d8ab303bc9b99f answers_sha256=3e4912c6591a46b123275f55bb290896c6e0ddf754cd279acda073aff6551eed unknown_commands=0
2026-12-02 08:27:27 UTC  DONE  all conditions hold
2026-12-02 08:55:11 UTC  APPLY  places=47 changed=22 page_sha256=f414c42a3f4973d3803420171ea9511a58d4bdf87e49898c7009ad0cb62f5d27 answers_sha256=2739cbc5dcf7e453486ffdb7fec86ce9c8157813b95db9bb9650de1b775f32b4 unknown_commands=0
2026-12-02 08:55:11 UTC  DONE  all conditions hold
2026-12-02 08:58:39 UTC  DONE  all conditions hold
2026-12-02 09:03:25 UTC  DONE  all conditions hold
```
