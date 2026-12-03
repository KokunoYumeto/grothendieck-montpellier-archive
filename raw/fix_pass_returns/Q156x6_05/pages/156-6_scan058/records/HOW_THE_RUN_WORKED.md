# How the run worked: Q156x6_05_156-6_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_05_156-6_058

Page: cote 156-6, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 13:33:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 15 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 4 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:13:56 UTC  PLACES  places=27 pictures=5 his=3 placed_by_map=28
2026-12-03 13:16:36 UTC  CROP  P01 P01_c01.jpg scan_box=679,87,943,167 size=700x212
2026-12-03 13:16:36 UTC  CROP  P02 P02_c01.jpg scan_box=882,106,969,201 size=641x700
2026-12-03 13:16:36 UTC  CROP  P03 P03_c01.jpg scan_box=1114,143,1263,216 size=700x343
2026-12-03 13:16:37 UTC  CROP  P05 P05_c01.jpg scan_box=840,207,1150,317 size=700x248
2026-12-03 13:16:37 UTC  CROP  P06 P06_c01.jpg scan_box=285,429,436,530 size=700x468
2026-12-03 13:16:37 UTC  CROP  P07 P07_c01.jpg scan_box=954,393,1137,505 size=700x428
2026-12-03 13:16:37 UTC  CROP  P08 P08_c01.jpg scan_box=1152,416,1290,504 size=700x446
2026-12-03 13:16:37 UTC  CROP  P09 P09_c01.jpg scan_box=1086,502,1241,639 size=700x619
2026-12-03 13:16:37 UTC  CROP  P09 P09_c02.jpg scan_box=1291,504,1635,641 size=700x279
2026-12-03 13:16:38 UTC  CROP  P11 P11_c01.jpg scan_box=1345,836,1479,928 size=700x481
2026-12-03 13:16:38 UTC  CROP  P12 P12_c01.jpg scan_box=1117,964,1305,1051 size=700x324
2026-12-03 13:16:38 UTC  CROP  P13 P13_c01.jpg scan_box=309,1131,796,1253 size=700x175
2026-12-03 13:16:38 UTC  CROP  P14 P14_c01.jpg scan_box=862,1058,982,1206 size=568x700
2026-12-03 13:16:38 UTC  CROP  P15 P15_c01.jpg scan_box=483,1190,941,1324 size=700x205
2026-12-03 13:16:38 UTC  CROP  P17 P17_c01.jpg scan_box=1428,1331,1636,1468 size=700x461
2026-12-03 13:16:38 UTC  CROP  P20 P20_c01.jpg scan_box=752,1889,1079,2017 size=700x274
2026-12-03 13:16:39 UTC  CROP  P21 P21_c01.jpg scan_box=1186,1852,1583,1992 size=700x247
2026-12-03 13:16:39 UTC  CROP  P22 P22_c01.jpg scan_box=1293,1975,1393,2084 size=642x700
2026-12-03 13:16:39 UTC  CROP  P23 P23_c01.jpg scan_box=1385,1979,1449,2077 size=457x700
2026-12-03 13:16:39 UTC  CROP  P24 P24_c01.jpg scan_box=599,2112,760,2201 size=700x387
2026-12-03 13:16:39 UTC  CROP  P26 P26_c01.jpg scan_box=789,2167,1028,2267 size=700x293
2026-12-03 13:16:39 UTC  CROP  P27 P27_c01.jpg scan_box=1089,2154,1364,2255 size=700x257
2026-12-03 13:16:40 UTC  CROP  P28 P28_c01.jpg scan_box=431,2254,531,2337 size=700x581
2026-12-03 13:16:40 UTC  CROP  P29 P29_c01.jpg scan_box=3,887,308,1463 size=371x700 on=page.jpg
2026-12-03 13:18:46 UTC  READINGS  places=27 letters=50 seen_sha256=8dc28ae2a51f5e422e695fb19de74ba15ad50d1d7ee1fd01a7559b75992fb2c6
2026-12-03 13:21:04 UTC  CROP  P23 P23_c02.jpg scan_box=1435,1991,1533,2068 size=700x550
2026-12-03 13:21:04 UTC  CROP  P13 P13_c02.jpg scan_box=342,1078,768,1168 size=700x148
2026-12-03 13:21:05 UTC  CROP  P28 P28_c02.jpg scan_box=1497,1736,1593,1847 size=605x700
2026-12-03 13:21:05 UTC  CROP  P26 P26_c02.jpg scan_box=733,2028,820,2108 size=700x644
2026-12-03 13:21:05 UTC  CROP  P09 P09_c03.jpg scan_box=1519,561,1639,640 size=700x461
2026-12-03 13:21:05 UTC  CROP  P26 P26_c03.jpg scan_box=1177,2083,1260,2162 size=700x666
2026-12-03 13:24:22 UTC  CROP  X01 X01_c01.jpg scan_box=469,430,866,558 size=700x226 on=G01
2026-12-03 13:26:28 UTC  APPLY  places=27 changed=19 page_sha256=74b95985c78021bcb364f419a5da2a21d696502a531ff3a609072020bdbb09e0 answers_sha256=a0344a5b812d067b526123feb68d013d679f550eace5c9601e19c7840712da24 unknown_commands=0
2026-12-03 13:26:28 UTC  DONE  all conditions hold
2026-12-03 13:33:46 UTC  DONE  all conditions hold
```
