# How the run worked: Q156x7_04_156-7_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_04_156-7_026

Page: cote 156-7, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 09:33:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 10 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 12 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:28:08 UTC  PLACES  places=28 pictures=8 his=0 placed_by_map=32
2026-12-03 09:29:15 UTC  CROP  P01 P01_c01.jpg scan_box=506,96,710,169 size=700x250
2026-12-03 09:29:15 UTC  CROP  P02 P02_c01.jpg scan_box=900,175,964,240 size=689x700
2026-12-03 09:29:15 UTC  CROP  P03 P03_c01.jpg scan_box=1470,181,1600,243 size=700x334
2026-12-03 09:29:15 UTC  CROP  P04 P04_c01.jpg scan_box=296,274,470,336 size=700x249
2026-12-03 09:29:15 UTC  CROP  P05 P05_c01.jpg scan_box=756,352,991,490 size=700x411
2026-12-03 09:29:15 UTC  CROP  P06 P06_c01.jpg scan_box=1245,407,1614,545 size=700x262
2026-12-03 09:29:16 UTC  CROP  P09 P09_c01.jpg scan_box=868,545,1090,609 size=700x202
2026-12-03 09:29:16 UTC  CROP  P11 P11_c01.jpg scan_box=602,710,770,783 size=700x304
2026-12-03 09:29:16 UTC  CROP  P12 P12_c01.jpg scan_box=862,692,1411,793 size=700x129 on=G03
2026-12-03 09:29:16 UTC  CROP  P15 P15_c01.jpg scan_box=503,878,825,981 size=700x224
2026-12-03 09:29:16 UTC  CROP  P16 P16_c01.jpg scan_box=281,982,609,1074 size=700x196
2026-12-03 09:29:16 UTC  CROP  P17 P17_c01.jpg scan_box=692,1026,1120,1115 size=700x146
2026-12-03 09:29:16 UTC  CROP  P18 P18_c01.jpg scan_box=515,1219,769,1283 size=700x176
2026-12-03 09:29:17 UTC  CROP  P20 P20_c01.jpg scan_box=655,1448,754,1508 size=700x424
2026-12-03 09:29:17 UTC  CROP  P21 P21_c01.jpg scan_box=613,1514,829,1580 size=700x214
2026-12-03 09:29:17 UTC  CROP  P21 P21_c02.jpg scan_box=1416,1534,1668,1642 size=700x300
2026-12-03 09:29:17 UTC  CROP  P22 P22_c01.jpg scan_box=261,1639,695,1726 size=700x140
2026-12-03 09:29:17 UTC  CROP  P23 P23_c01.jpg scan_box=884,1715,1646,1780 size=700x60
2026-12-03 09:29:17 UTC  CROP  P24 P24_c01.jpg scan_box=793,1769,1080,1858 size=700x217
2026-12-03 09:29:17 UTC  CROP  P25 P25_c01.jpg scan_box=1026,1740,1602,1836 size=700x117
2026-12-03 09:29:18 UTC  CROP  P26 P26_c01.jpg scan_box=317,1979,1271,2050 size=700x52
2026-12-03 09:29:18 UTC  CROP  P28 P28_c01.jpg scan_box=265,2245,697,2298 size=700x86
2026-12-03 09:29:18 UTC  CROP  P29 P29_c01.jpg scan_box=1150,2210,1387,2278 size=700x201
2026-12-03 09:29:18 UTC  CROP  P30 P30_c01.jpg scan_box=345,2278,546,2334 size=700x195
2026-12-03 09:29:18 UTC  CROP  P31 P31_c01.jpg scan_box=997,2305,1086,2347 size=700x330
2026-12-03 09:29:18 UTC  CROP  P32 P32_c01.jpg scan_box=1320,2297,1456,2341 size=700x226
2026-12-03 09:29:18 UTC  CROP  P33 P33_c01.jpg scan_box=8,352,488,929 size=582x700
2026-12-03 09:29:19 UTC  CROP  P34 P34_c01.jpg scan_box=16,1654,296,2023 size=531x700 on=page.jpg
2026-12-03 09:29:19 UTC  CROP  P35 P35_c01.jpg scan_box=8,368,500,933 size=610x700 on=page.jpg
2026-12-03 09:30:25 UTC  READINGS  places=28 letters=54 seen_sha256=ddbf01260659a7bb74bf706b8a7084f380b19af249e3cf411a18feb181789b99
2026-12-03 09:31:23 UTC  CROP  P34 P34_c02.jpg scan_box=12,364,500,933 size=600x700 on=page.jpg
2026-12-03 09:31:23 UTC  CROP  P35 P35_c02.jpg scan_box=16,1654,296,2023 size=531x700 on=page.jpg
2026-12-03 09:31:23 UTC  CROP  P26 P26_c02.jpg scan_box=992,1976,1289,2042 size=700x156
2026-12-03 09:33:05 UTC  APPLY  places=28 changed=15 page_sha256=25c0e629494c1843727ee627593808bdcae6f6c5d53027f26205f880772be327 answers_sha256=ba0b1e1e3fe643d0c7bdf2bad4e0a0672484287527099b1d9e705373f3a1404d unknown_commands=0
2026-12-03 09:33:05 UTC  DONE  all conditions hold
```
