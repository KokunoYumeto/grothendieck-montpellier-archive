# How the run worked: Q156x6_09_156-6_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_09_156-6_078

Page: cote 156-6, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 14:41:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 11 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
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
| HIS | 2 |
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:27:50 UTC  PLACES  places=31 pictures=4 his=11 placed_by_map=41
2026-12-03 14:29:40 UTC  CROP  P01 P01_c01.jpg scan_box=704,21,829,107 size=700x482
2026-12-03 14:29:40 UTC  CROP  P02 P02_c01.jpg scan_box=545,96,801,193 size=700x265
2026-12-03 14:29:40 UTC  CROP  P03 P03_c01.jpg scan_box=1054,103,1254,179 size=700x266
2026-12-03 14:29:40 UTC  CROP  P05 P05_c01.jpg scan_box=971,182,1159,273 size=700x339
2026-12-03 14:29:41 UTC  CROP  P09 P09_c01.jpg scan_box=777,279,979,379 size=700x347
2026-12-03 14:29:41 UTC  CROP  P12 P12_c01.jpg scan_box=494,384,719,463 size=700x246
2026-12-03 14:29:41 UTC  CROP  P13 P13_c01.jpg scan_box=954,376,1163,442 size=700x221
2026-12-03 14:29:41 UTC  CROP  P15 P15_c01.jpg scan_box=962,422,1091,512 size=700x488
2026-12-03 14:29:41 UTC  CROP  P18 P18_c01.jpg scan_box=962,771,1332,882 size=700x210 on=G01
2026-12-03 14:29:41 UTC  CROP  P19 P19_c01.jpg scan_box=296,945,873,1171 size=700x274
2026-12-03 14:29:42 UTC  CROP  P20 P20_c01.jpg scan_box=287,1213,755,1299 size=700x129
2026-12-03 14:29:42 UTC  CROP  P21 P21_c01.jpg scan_box=12,1144,736,1248 size=700x101
2026-12-03 14:29:42 UTC  CROP  P22 P22_c01.jpg scan_box=765,1153,938,1237 size=700x340
2026-12-03 14:29:42 UTC  CROP  P23 P23_c01.jpg scan_box=921,1085,1202,1241 size=700x389
2026-12-03 14:29:42 UTC  CROP  P24 P24_c01.jpg scan_box=278,1273,613,1388 size=700x240
2026-12-03 14:29:42 UTC  CROP  P25 P25_c01.jpg scan_box=14,1340,733,1446 size=700x103
2026-12-03 14:29:43 UTC  CROP  P26 P26_c01.jpg scan_box=292,1436,864,1541 size=700x128
2026-12-03 14:30:53 UTC  CROP  P27 P27_c01.jpg scan_box=610,1520,981,1636 size=700x219
2026-12-03 14:30:53 UTC  CROP  P28 P28_c01.jpg scan_box=264,1607,566,1712 size=700x243
2026-12-03 14:30:53 UTC  CROP  P29 P29_c01.jpg scan_box=580,1605,712,1699 size=700x498
2026-12-03 14:30:54 UTC  CROP  P30 P30_c01.jpg scan_box=920,1564,1180,1694 size=700x350
2026-12-03 14:30:54 UTC  CROP  P31 P31_c01.jpg scan_box=267,1701,472,1792 size=700x311
2026-12-03 14:30:54 UTC  CROP  P32 P32_c01.jpg scan_box=1458,1610,1657,1726 size=700x408
2026-12-03 14:30:54 UTC  CROP  P33 P33_c01.jpg scan_box=890,1731,1086,1836 size=700x375
2026-12-03 14:30:54 UTC  CROP  P34 P34_c01.jpg scan_box=273,1818,841,1941 size=700x152
2026-12-03 14:30:54 UTC  CROP  P35 P35_c01.jpg scan_box=267,1931,436,2038 size=700x443
2026-12-03 14:30:55 UTC  CROP  P38 P38_c01.jpg scan_box=1352,1828,1545,1950 size=700x442
2026-12-03 14:30:55 UTC  CROP  P39 P39_c01.jpg scan_box=443,2208,886,2288 size=700x126
2026-12-03 14:30:55 UTC  CROP  P40 P40_c01.jpg scan_box=450,2283,537,2353 size=700x563
2026-12-03 14:30:55 UTC  CROP  P41 P41_c01.jpg scan_box=1048,2271,1325,2344 size=700x184
2026-12-03 14:30:55 UTC  CROP  P42 P42_c01.jpg scan_box=32,502,296,849 size=533x700 on=G01
2026-12-03 14:31:27 UTC  CROP  P38 P38_c02.jpg scan_box=1142,1852,1354,1943 size=700x300
2026-12-03 14:31:27 UTC  CROP  P39 P39_c02.jpg scan_box=681,2211,779,2284 size=700x521
2026-12-03 14:33:04 UTC  READINGS  places=31 letters=61 seen_sha256=f8d635f0b75e20080dc48501c6d4ec8667edc3e99e776aac49abbad457d69c9b
2026-12-03 14:40:36 UTC  APPLY  places=31 changed=13 page_sha256=38f95c29d9756ed4350506b365a8435f9fa4456280695405acebebf02b18e1fc answers_sha256=243493553e8a7d3290650b128e226538f989aa477218a2c1b9ac3ab9a95d08b1 unknown_commands=0
2026-12-03 14:40:36 UTC  DONE  all conditions hold
2026-12-03 14:41:12 UTC  DONE  all conditions hold
```
