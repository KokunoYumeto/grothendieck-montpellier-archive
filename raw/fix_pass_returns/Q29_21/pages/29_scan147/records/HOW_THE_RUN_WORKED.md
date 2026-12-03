# How the run worked: Q29_21_29_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_21_29_147

Page: cote 29, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 12:10:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:02:02 UTC  PLACES  places=29 pictures=3 his=9 placed_by_map=28
2026-12-03 12:03:23 UTC  CROP  P01 P01_c01.jpg scan_box=806,32,1168,123 size=700x176
2026-12-03 12:03:24 UTC  CROP  P01 P01_c02.jpg scan_box=1195,37,1571,122 size=700x158
2026-12-03 12:03:24 UTC  CROP  P02 P02_c01.jpg scan_box=238,118,378,193 size=700x375
2026-12-03 12:03:24 UTC  CROP  P03 P03_c01.jpg scan_box=1273,141,1476,214 size=700x252
2026-12-03 12:03:24 UTC  CROP  P04 P04_c01.jpg scan_box=395,194,452,242 size=700x589
2026-12-03 12:03:24 UTC  CROP  P05 P05_c01.jpg scan_box=530,191,585,243 size=700x662
2026-12-03 12:03:24 UTC  CROP  P06 P06_c01.jpg scan_box=970,196,1051,250 size=700x467
2026-12-03 12:03:25 UTC  CROP  P07 P07_c01.jpg scan_box=1037,197,1118,255 size=700x501
2026-12-03 12:03:25 UTC  CROP  P08 P08_c01.jpg scan_box=271,254,751,323 size=700x101
2026-12-03 12:03:25 UTC  CROP  P09 P09_c01.jpg scan_box=792,252,852,322 size=600x700
2026-12-03 12:03:25 UTC  CROP  P10 P10_c01.jpg scan_box=865,263,963,313 size=700x357
2026-12-03 12:03:25 UTC  CROP  P11 P11_c01.jpg scan_box=1299,256,1366,316 size=700x627
2026-12-03 12:03:25 UTC  CROP  P12 P12_c01.jpg scan_box=1416,257,1480,331 size=605x700
2026-12-03 12:03:26 UTC  CROP  P13 P13_c01.jpg scan_box=281,326,801,380 size=700x73
2026-12-03 12:03:26 UTC  CROP  P14 P14_c01.jpg scan_box=541,390,691,448 size=700x271
2026-12-03 12:03:26 UTC  CROP  P15 P15_c01.jpg scan_box=684,394,929,450 size=700x160
2026-12-03 12:03:26 UTC  CROP  P16 P16_c01.jpg scan_box=981,394,1034,449 size=675x700
2026-12-03 12:03:26 UTC  CROP  P19 P19_c01.jpg scan_box=1257,395,1518,440 size=700x121
2026-12-03 12:03:26 UTC  CROP  P20 P20_c01.jpg scan_box=675,435,1403,491 size=700x54
2026-12-03 12:03:26 UTC  CROP  P21 P21_c01.jpg scan_box=709,528,955,605 size=700x219
2026-12-03 12:03:27 UTC  CROP  P21 P21_c02.jpg scan_box=1180,523,1317,594 size=700x363
2026-12-03 12:03:27 UTC  CROP  P24 P24_c01.jpg scan_box=421,686,845,769 size=700x137
2026-12-03 12:03:27 UTC  CROP  P25 P25_c01.jpg scan_box=1032,733,1266,921 size=700x562
2026-12-03 12:03:27 UTC  CROP  P26 P26_c01.jpg scan_box=738,920,886,1095 size=592x700
2026-12-03 12:03:27 UTC  CROP  P27 P27_c01.jpg scan_box=179,1076,378,1190 size=700x401 on=page.jpg
2026-12-03 12:03:27 UTC  CROP  P28 P28_c01.jpg scan_box=382,1315,624,1397 size=700x237
2026-12-03 12:03:28 UTC  CROP  P29 P29_c01.jpg scan_box=293,1385,725,1568 size=700x297 on=page.jpg
2026-12-03 12:04:34 UTC  CROP  P14 P14_c02.jpg scan_box=1361,301,1659,389 size=700x207 on=page.jpg
2026-12-03 12:04:35 UTC  CROP  P15 P15_c02.jpg scan_box=394,394,687,446 size=700x124
2026-12-03 12:04:35 UTC  CROP  P20 P20_c02.jpg scan_box=1233,426,1379,479 size=700x254
2026-12-03 12:04:35 UTC  CROP  P24 P24_c02.jpg scan_box=669,705,756,759 size=700x434
2026-12-03 12:04:58 UTC  CROP  X01 X01_c01.jpg scan_box=275,391,472,447 size=700x199 on=G01
2026-12-03 12:06:11 UTC  READINGS  places=29 letters=58 seen_sha256=87fc72540bad46c8358940e6da03ef4dc13c4027f691fc467bd5cec4b429cfce
2026-12-03 12:10:02 UTC  APPLY  places=29 changed=14 page_sha256=819ede5da3f6834ea33696869dd35672f42030a3ca8b5f8b1e92bb39e563220a answers_sha256=2292d0234434c8ac702cca09cef3aaab9a52816268a0203dfc0d35d249515e31 unknown_commands=0
2026-12-03 12:10:02 UTC  DONE  all conditions hold
```
