# How the run worked: Q156x8_20_156-8_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_20_156-8_103

Page: cote 156-8, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 13:15:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:47:39 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=27
2026-12-03 12:50:16 UTC  CROP  P01 P01_c01.jpg scan_box=826,14,910,76 size=700x517
2026-12-03 12:50:16 UTC  CROP  P02 P02_c01.jpg scan_box=874,97,968,175 size=700x581
2026-12-03 12:50:17 UTC  CROP  P03 P03_c01.jpg scan_box=724,226,864,370 size=681x700
2026-12-03 12:50:17 UTC  CROP  P04 P04_c01.jpg scan_box=725,327,861,378 size=700x262
2026-12-03 12:50:17 UTC  CROP  P05 P05_c01.jpg scan_box=1162,174,1398,275 size=700x300
2026-12-03 12:50:18 UTC  CROP  P05 P05_c02.jpg scan_box=379,358,602,461 size=700x323
2026-12-03 12:50:18 UTC  CROP  P06 P06_c01.jpg scan_box=1423,194,1644,361 size=700x529
2026-12-03 12:50:18 UTC  CROP  P06 P06_c02.jpg scan_box=1116,263,1276,361 size=700x429
2026-12-03 12:50:19 UTC  CROP  P07 P07_c01.jpg scan_box=1168,355,1305,444 size=700x455
2026-12-03 12:50:19 UTC  CROP  P07 P07_c02.jpg scan_box=1185,441,1311,530 size=700x494
2026-12-03 12:50:20 UTC  CROP  P09 P09_c01.jpg scan_box=235,772,351,859 size=700x525
2026-12-03 12:50:20 UTC  CROP  P10 P10_c01.jpg scan_box=578,788,754,860 size=700x286
2026-12-03 12:50:20 UTC  CROP  P11 P11_c01.jpg scan_box=893,777,1003,847 size=700x445
2026-12-03 12:50:21 UTC  CROP  P12 P12_c01.jpg scan_box=1097,726,1251,922 size=550x700
2026-12-03 12:50:21 UTC  CROP  P13 P13_c01.jpg scan_box=711,896,1059,987 size=700x183
2026-12-03 12:50:21 UTC  CROP  P14 P14_c01.jpg scan_box=275,1078,646,1195 size=700x221
2026-12-03 12:50:22 UTC  CROP  P15 P15_c01.jpg scan_box=947,1080,1158,1185 size=700x348
2026-12-03 12:50:22 UTC  CROP  P16 P16_c01.jpg scan_box=1334,1189,1539,1286 size=700x331
2026-12-03 12:50:22 UTC  CROP  P17 P17_c01.jpg scan_box=1614,1277,1670,1378 size=388x700
2026-12-03 12:50:23 UTC  CROP  P19 P19_c01.jpg scan_box=895,1594,1173,1692 size=700x247
2026-12-03 12:50:23 UTC  CROP  P20 P20_c01.jpg scan_box=753,1694,898,1773 size=700x381
2026-12-03 12:50:23 UTC  CROP  P21 P21_c01.jpg scan_box=370,1801,500,1875 size=700x398
2026-12-03 12:50:24 UTC  CROP  P22 P22_c01.jpg scan_box=1251,1767,1522,1864 size=700x251
2026-12-03 12:50:24 UTC  CROP  P23 P23_c01.jpg scan_box=488,1857,777,1957 size=700x242
2026-12-03 12:50:25 UTC  CROP  P24 P24_c01.jpg scan_box=549,1945,771,2018 size=700x230
2026-12-03 12:50:25 UTC  CROP  P25 P25_c01.jpg scan_box=1256,1886,1668,1979 size=700x158
2026-12-03 12:50:25 UTC  CROP  P26 P26_c01.jpg scan_box=665,2000,872,2079 size=700x267
2026-12-03 12:50:26 UTC  CROP  P27 P27_c01.jpg scan_box=375,2077,664,2161 size=700x203
2026-12-03 12:50:26 UTC  CROP  P28 P28_c01.jpg scan_box=841,2076,927,2153 size=700x627
2026-12-03 12:50:27 UTC  CROP  P29 P29_c01.jpg scan_box=1024,2035,1299,2126 size=700x232
2026-12-03 12:50:27 UTC  CROP  P30 P30_c01.jpg scan_box=743,2144,1049,2226 size=700x188
2026-12-03 12:50:27 UTC  CROP  P31 P31_c01.jpg scan_box=32,351,284,563 size=700x589 on=page.jpg
2026-12-03 12:54:31 UTC  READINGS  places=30 letters=58 seen_sha256=9a0e3a1e588ef040f01405be217c78bd113099fef9e4e388cc51d208030b042d
2026-12-03 12:57:21 UTC  CROP  P05 P05_c03.jpg scan_box=1375,274,1452,350 size=700x691
2026-12-03 12:57:22 UTC  CROP  P17 P17_c02.jpg scan_box=1476,1174,1680,1402 size=626x700 on=page.jpg
2026-12-03 12:57:22 UTC  CROP  P25 P25_c02.jpg scan_box=1485,1888,1668,1951 size=700x241
2026-12-03 13:03:06 UTC  APPLY  places=30 changed=10 page_sha256=bf9d38f4b8c7b149eee127103f08382412e18b6199477d120071add35832af0c answers_sha256=aa5233fd0488e3348d505f60f3d3a67cf2051212d0d939e642af2b0aa2077df8 unknown_commands=0
2026-12-03 13:03:06 UTC  DONE  all conditions hold
2026-12-03 13:15:13 UTC  DONE  all conditions hold
```
