# How the run worked: FIXA76_77_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA76_77_015

Page: cote 77, scan 15. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:08:08 UTC  PLACES  places=35 pictures=8 his=0 placed_by_map=0
2026-12-01 11:09:13 UTC  CROP  P01 P01_c01.jpg scan_box=1204,98,1524,182 size=700x184
2026-12-01 11:09:13 UTC  CROP  P04 P04_c01.jpg scan_box=768,185,974,259 size=700x251
2026-12-01 11:09:13 UTC  CROP  P06 P06_c01.jpg scan_box=1153,278,1226,384 size=482x700
2026-12-01 11:09:13 UTC  CROP  P07 P07_c01.jpg scan_box=626,367,870,488 size=700x347 on=page.jpg
2026-12-01 11:09:13 UTC  CROP  P07 P07_c02.jpg scan_box=1273,367,1457,488 size=700x460 on=page.jpg
2026-12-01 11:09:13 UTC  CROP  P13 P13_c01.jpg scan_box=1241,895,1669,1071 size=700x288 on=page.jpg
2026-12-01 11:09:13 UTC  CROP  P15 P15_c01.jpg scan_box=1042,1167,1174,1307 size=660x700 on=page.jpg
2026-12-01 11:09:13 UTC  CROP  P16 P16_c01.jpg scan_box=578,1302,787,1447 size=700x486 on=page.jpg
2026-12-01 11:09:13 UTC  CROP  P16 P16_c02.jpg scan_box=1062,1302,1290,1447 size=700x445 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P17 P17_c01.jpg scan_box=886,1518,1226,1639 size=700x249 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P19 P19_c01.jpg scan_box=714,1602,1405,1763 size=700x163 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P20 P20_c01.jpg scan_box=1493,1630,1653,1771 size=700x617 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P23 P23_c01.jpg scan_box=782,1866,1118,1982 size=700x242 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P24 P24_c01.jpg scan_box=27,1870,323,2178 size=673x700 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P25 P25_c01.jpg scan_box=439,1978,639,2102 size=700x434 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P26 P26_c01.jpg scan_box=1098,1974,1338,2110 size=700x397 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P27 P27_c01.jpg scan_box=1329,1978,1525,2098 size=700x429 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P28 P28_c01.jpg scan_box=1449,2110,1621,2234 size=700x505 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P29 P29_c01.jpg scan_box=990,2178,1202,2282 size=700x343 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P30 P30_c01.jpg scan_box=1429,2182,1541,2314 size=594x700 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P31 P31_c01.jpg scan_box=578,2206,1282,2318 size=700x111 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P33 P33_c01.jpg scan_box=475,2270,587,2358 size=700x550 on=page.jpg
2026-12-01 11:09:14 UTC  CROP  P35 P35_c01.jpg scan_box=27,2286,128,2358 size=700x499 on=page.jpg
2026-12-01 15:06:06 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=22
2026-12-01 15:07:03 UTC  CROP  P08 P08_c01.jpg scan_box=711,622,1285,706 size=700x102
2026-12-01 15:07:03 UTC  CROP  P16 P16_c03.jpg scan_box=847,1303,1039,1410 size=700x390
2026-12-01 15:07:03 UTC  CROP  P18 P18_c01.jpg scan_box=605,1651,680,1759 size=486x700
2026-12-01 15:07:03 UTC  CROP  P21 P21_c01.jpg scan_box=316,1738,670,1872 size=700x265
2026-12-01 15:07:03 UTC  CROP  P30 P30_c02.jpg scan_box=1376,2189,1459,2260 size=700x599
2026-12-01 15:07:03 UTC  CROP  P31 P31_c02.jpg scan_box=567,2231,647,2288 size=700x499
2026-12-01 15:07:03 UTC  CROP  P24 P24_c02.jpg scan_box=58,1969,124,2039 size=660x700 on=G04
2026-12-01 15:07:38 UTC  READINGS  places=23 letters=37 seen_sha256=b3802209f19f45816c57ff02c62e1d336eec633d26312f927113967715474670
2026-12-01 15:08:03 UTC  CROP  P04 P04_c02.jpg scan_box=765,179,977,255 size=700x251
2026-12-01 15:08:03 UTC  CROP  P26 P26_c02.jpg scan_box=1238,2009,1333,2122 size=588x700
2026-12-01 15:08:03 UTC  CROP  P31 P31_c03.jpg scan_box=635,2220,1087,2309 size=700x138
2026-12-01 15:08:03 UTC  CROP  P13 P13_c02.jpg scan_box=1276,911,1662,1038 size=700x230
2026-12-01 15:09:08 UTC  APPLY  places=23 changed=7 page_sha256=055bebad26f9244778a7326a160261c22c47c00b4a620575ec2727088794d5bc answers_sha256=4337f6d95e487937a4c4d6cd380df5f498ac8fb441e4a785286770a8924df844 unknown_commands=0
2026-12-01 15:09:11 UTC  DONE  all conditions hold
2026-12-01 15:44:40 UTC  READINGS  places=23 letters=37 seen_sha256=647eb1f57be9f64769dcf33757939b2ac2d018938e365ddae0b78ab8c750a666
2026-12-01 15:44:40 UTC  APPLY  places=23 changed=7 page_sha256=055bebad26f9244778a7326a160261c22c47c00b4a620575ec2727088794d5bc answers_sha256=4337f6d95e487937a4c4d6cd380df5f498ac8fb441e4a785286770a8924df844 unknown_commands=0
2026-12-01 15:44:40 UTC  DONE  all conditions hold
2026-12-01 15:45:02 UTC  DONE  all conditions hold
```
