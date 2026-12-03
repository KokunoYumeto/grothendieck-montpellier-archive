# How the run worked: Q156x7_05_156-7_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_05_156-7_032

Page: cote 156-7, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 8 |
| PAGE | 3 |
| PLAIN | 9 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 25 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 17 |
| kept, without a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:40 UTC  PLACES  places=35 pictures=5 his=1 placed_by_map=36
2026-12-03 11:55:54 UTC  CROP  P01 P01_c01.jpg scan_box=647,116,763,183 size=700x404
2026-12-03 11:55:54 UTC  CROP  P02 P02_c01.jpg scan_box=1225,103,1482,194 size=700x248
2026-12-03 11:55:54 UTC  CROP  P03 P03_c01.jpg scan_box=517,195,732,275 size=700x260
2026-12-03 11:55:55 UTC  CROP  P04 P04_c01.jpg scan_box=1401,199,1525,274 size=700x423
2026-12-03 11:55:55 UTC  CROP  P05 P05_c01.jpg scan_box=640,285,835,364 size=700x284
2026-12-03 11:55:55 UTC  CROP  P06 P06_c01.jpg scan_box=897,297,1111,381 size=700x275
2026-12-03 11:55:55 UTC  CROP  P07 P07_c01.jpg scan_box=255,395,323,515 size=397x700
2026-12-03 11:55:55 UTC  CROP  P11 P11_c01.jpg scan_box=1088,401,1290,570 size=700x586
2026-12-03 11:55:55 UTC  CROP  P12 P12_c01.jpg scan_box=624,584,1090,657 size=700x110
2026-12-03 11:55:55 UTC  CROP  P16 P16_c01.jpg scan_box=616,678,1002,894 size=700x392
2026-12-03 11:55:56 UTC  CROP  P17 P17_c01.jpg scan_box=1231,608,1455,797 size=700x591
2026-12-03 11:55:56 UTC  CROP  P18 P18_c01.jpg scan_box=1140,746,1577,847 size=700x162
2026-12-03 11:55:56 UTC  CROP  P19 P19_c01.jpg scan_box=310,872,834,996 size=700x166
2026-12-03 11:55:56 UTC  CROP  P21 P21_c01.jpg scan_box=316,990,504,1066 size=700x283
2026-12-03 11:55:56 UTC  CROP  P24 P24_c01.jpg scan_box=333,1123,693,1240 size=700x228
2026-12-03 11:55:56 UTC  CROP  P29 P29_c01.jpg scan_box=1223,1198,1465,1402 size=700x590
2026-12-03 11:55:57 UTC  CROP  P30 P30_c01.jpg scan_box=475,1451,640,1521 size=700x297
2026-12-03 11:55:57 UTC  CROP  P34 P34_c01.jpg scan_box=364,1928,531,2016 size=700x369
2026-12-03 11:55:57 UTC  CROP  P35 P35_c01.jpg scan_box=357,2009,661,2091 size=700x189
2026-12-03 11:55:57 UTC  CROP  P36 P36_c01.jpg scan_box=373,2083,655,2147 size=700x159
2026-12-03 11:55:57 UTC  CROP  P38 P38_c01.jpg scan_box=900,2010,1153,2112 size=700x282
2026-12-03 11:55:57 UTC  CROP  P41 P41_c01.jpg scan_box=379,2203,812,2297 size=700x152
2026-12-03 11:55:58 UTC  CROP  P42 P42_c01.jpg scan_box=938,2177,1186,2264 size=700x246
2026-12-03 11:55:58 UTC  CROP  P43 P43_c01.jpg scan_box=1185,2174,1257,2246 size=700x700
2026-12-03 11:55:58 UTC  CROP  P44 P44_c01.jpg scan_box=769,2257,947,2337 size=700x315
2026-12-03 11:55:58 UTC  CROP  P45 P45_c01.jpg scan_box=1568,2256,1643,2338 size=640x700
2026-12-03 11:57:19 UTC  READINGS  places=35 letters=65 seen_sha256=b0e5c03569aad909ba9ab6961850fb2f5df97db9d46909da4ee05db4bb850d95
2026-12-03 11:59:16 UTC  CROP  X01 X01_c01.jpg scan_box=1100,2273,1193,2336 size=700x474 on=G05
2026-12-03 12:01:02 UTC  APPLY  places=35 changed=9 page_sha256=3368012fc74105a7c69e7f1f64505e85c198515c0f1aee8df5f49d99a60460ca answers_sha256=4790b46cae5bd267e804296fda3c6435eba63917f44165e31e1851a35a653c0b unknown_commands=0
2026-12-03 12:01:02 UTC  DONE  all conditions hold
2026-12-03 12:14:39 UTC  DONE  all conditions hold
```
