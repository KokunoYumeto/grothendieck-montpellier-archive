# How the run worked: Q64_13_64_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_13_64_014

Page: cote 64, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 26 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:19:55 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=31
2026-12-03 14:21:06 UTC  CROP  P03 P03_c01.jpg scan_box=685,204,908,271 size=700x210
2026-12-03 14:21:06 UTC  CROP  P05 P05_c01.jpg scan_box=1096,471,1321,541 size=700x218
2026-12-03 14:21:06 UTC  CROP  P07 P07_c01.jpg scan_box=759,672,857,725 size=700x379
2026-12-03 14:21:06 UTC  CROP  P10 P10_c01.jpg scan_box=1127,829,1221,882 size=700x395
2026-12-03 14:21:06 UTC  CROP  P12 P12_c01.jpg scan_box=266,1052,426,1141 size=700x389
2026-12-03 14:21:07 UTC  CROP  P14 P14_c01.jpg scan_box=459,1146,597,1219 size=700x370
2026-12-03 14:21:07 UTC  CROP  P15 P15_c01.jpg scan_box=900,1099,1249,1221 size=700x245
2026-12-03 14:21:07 UTC  CROP  P16 P16_c01.jpg scan_box=573,1204,823,1307 size=700x288
2026-12-03 14:21:07 UTC  CROP  P17 P17_c01.jpg scan_box=1401,1305,1493,1379 size=700x563
2026-12-03 14:21:07 UTC  CROP  P18 P18_c01.jpg scan_box=1492,1293,1650,1399 size=700x470
2026-12-03 14:21:07 UTC  CROP  P19 P19_c01.jpg scan_box=251,1454,344,1535 size=700x610
2026-12-03 14:21:07 UTC  CROP  P20 P20_c01.jpg scan_box=551,1435,719,1509 size=700x308
2026-12-03 14:21:08 UTC  CROP  P22 P22_c01.jpg scan_box=497,1821,723,1900 size=700x245
2026-12-03 14:21:08 UTC  CROP  P23 P23_c01.jpg scan_box=861,1810,1103,1877 size=700x194
2026-12-03 14:21:08 UTC  CROP  P24 P24_c01.jpg scan_box=497,1900,614,1976 size=700x455
2026-12-03 14:21:08 UTC  CROP  P25 P25_c01.jpg scan_box=1292,1954,1428,2022 size=700x350
2026-12-03 14:21:08 UTC  CROP  P27 P27_c01.jpg scan_box=528,2060,622,2121 size=700x454 on=G05
2026-12-03 14:21:08 UTC  CROP  P28 P28_c01.jpg scan_box=647,2051,824,2130 size=700x312 on=G05
2026-12-03 14:21:08 UTC  CROP  P31 P31_c01.jpg scan_box=1349,2099,1459,2191 size=700x585
2026-12-03 14:21:09 UTC  CROP  P32 P32_c01.jpg scan_box=127,1867,459,2175 size=700x649 on=page.jpg
2026-12-03 14:21:09 UTC  CROP  P34 P34_c01.jpg scan_box=287,1919,427,2063 size=681x700 on=page.jpg
2026-12-03 14:21:09 UTC  CROP  P35 P35_c01.jpg scan_box=155,1927,372,2063 size=700x439 on=page.jpg
2026-12-03 14:21:09 UTC  CROP  P37 P37_c01.jpg scan_box=263,1831,463,2027 size=700x686 on=page.jpg
2026-12-03 14:21:09 UTC  CROP  P38 P38_c01.jpg scan_box=263,1875,467,2115 size=595x700 on=page.jpg
2026-12-03 14:22:25 UTC  READINGS  places=29 letters=57 seen_sha256=6d060a85cd64ae0db6c2e93e36bf5d7342b8b0003a1bc5800758ee5822b2c60b
2026-12-03 14:23:57 UTC  CROP  X01 X01_c01.jpg scan_box=514,1052,593,1103 size=700x452 on=G03
2026-12-03 14:23:57 UTC  CROP  X02 X02_c01.jpg scan_box=513,1949,1103,2059 size=700x131 on=G04
2026-12-03 14:23:57 UTC  CROP  P25 P25_c02.jpg scan_box=1238,1959,1531,2033 size=700x177 on=G04
2026-12-03 14:30:37 UTC  APPLY  places=29 changed=10 page_sha256=73c65b64c8dccc99810749746cc1c3336aa5abcb425546250fa46a18cdf5aa0d answers_sha256=2aa31a6f241cd74ce6f43622f80ed553021dacc5d485d14e5cec994736105913 unknown_commands=0
2026-12-03 14:30:37 UTC  DONE  all conditions hold
2026-12-03 14:50:17 UTC  DONE  all conditions hold
```
