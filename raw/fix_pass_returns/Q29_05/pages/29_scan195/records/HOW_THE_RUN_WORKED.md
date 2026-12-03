# How the run worked: Q29_05_29_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_05_29_195

Page: cote 29, scan 195. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:40:07 UTC  PLACES  places=30 pictures=7 his=7 placed_by_map=38
2026-12-03 08:41:52 UTC  CROP  P01 P01_c01.jpg scan_box=204,80,500,130 size=700x118
2026-12-03 08:41:52 UTC  CROP  P02 P02_c01.jpg scan_box=486,143,640,194 size=700x232
2026-12-03 08:41:52 UTC  CROP  P03 P03_c01.jpg scan_box=902,138,1022,189 size=700x298
2026-12-03 08:41:53 UTC  CROP  P04 P04_c01.jpg scan_box=445,202,598,265 size=700x288
2026-12-03 08:41:53 UTC  CROP  P05 P05_c01.jpg scan_box=205,276,282,350 size=700x673
2026-12-03 08:41:53 UTC  CROP  P07 P07_c01.jpg scan_box=456,330,798,411 size=700x166
2026-12-03 08:41:53 UTC  CROP  P09 P09_c01.jpg scan_box=556,405,644,452 size=700x374
2026-12-03 08:41:53 UTC  CROP  P10 P10_c01.jpg scan_box=1554,387,1677,457 size=700x398
2026-12-03 08:41:53 UTC  CROP  P13 P13_c01.jpg scan_box=1304,653,1522,726 size=700x234
2026-12-03 08:41:53 UTC  CROP  P14 P14_c01.jpg scan_box=822,710,985,767 size=700x245
2026-12-03 08:41:54 UTC  CROP  P15 P15_c01.jpg scan_box=1326,708,1480,770 size=700x282
2026-12-03 08:41:54 UTC  CROP  P16 P16_c01.jpg scan_box=1418,759,1520,835 size=700x522
2026-12-03 08:41:54 UTC  CROP  P17 P17_c01.jpg scan_box=236,920,396,1026 size=700x464
2026-12-03 08:41:54 UTC  CROP  P20 P20_c01.jpg scan_box=764,1194,1069,1271 size=700x177
2026-12-03 08:41:54 UTC  CROP  P21 P21_c01.jpg scan_box=1465,1175,1593,1260 size=700x465
2026-12-03 08:41:54 UTC  CROP  P25 P25_c01.jpg scan_box=652,1497,812,1584 size=700x381
2026-12-03 08:41:54 UTC  CROP  P26 P26_c01.jpg scan_box=975,1502,1420,1594 size=700x145
2026-12-03 08:41:55 UTC  CROP  P29 P29_c01.jpg scan_box=932,1675,1170,1751 size=700x224
2026-12-03 08:41:55 UTC  CROP  P30 P30_c01.jpg scan_box=915,1751,1177,1827 size=700x203
2026-12-03 08:41:55 UTC  CROP  P33 P33_c01.jpg scan_box=527,1829,756,1882 size=700x162
2026-12-03 08:41:55 UTC  CROP  P37 P37_c01.jpg scan_box=847,1940,1032,2028 size=700x333
2026-12-03 08:41:55 UTC  CROP  P38 P38_c01.jpg scan_box=999,1943,1106,2019 size=700x497
2026-12-03 08:41:55 UTC  CROP  P40 P40_c01.jpg scan_box=12,190,178,427 size=490x700
2026-12-03 08:41:56 UTC  CROP  P11 P11_c01.jpg scan_box=716,468,846,534 size=700x355
2026-12-03 08:42:42 UTC  CROP  P13 P13_c02.jpg scan_box=489,660,993,723 size=700x88
2026-12-03 08:42:42 UTC  CROP  P29 P29_c02.jpg scan_box=557,1666,933,1757 size=700x169
2026-12-03 08:42:42 UTC  CROP  P40 P40_c02.jpg scan_box=11,182,202,457 size=486x700 on=page.jpg
2026-12-03 08:42:42 UTC  CROP  P27 P27_c01.jpg scan_box=1402,1497,1672,1584 size=700x226
2026-12-03 08:43:48 UTC  READINGS  places=30 letters=59 seen_sha256=f696dad439673d864ec09ba0b85a4b76353bf5de1719b49d568398c293b625f0
2026-12-03 08:45:39 UTC  CROP  P19 P19_c01.jpg scan_box=244,1183,376,1280 size=700x514
2026-12-03 08:45:39 UTC  CROP  P29 P29_c03.jpg scan_box=749,1678,944,1760 size=700x294
2026-12-03 08:45:39 UTC  CROP  P40 P40_c03.jpg scan_box=90,301,178,370 size=700x549
2026-12-03 08:45:39 UTC  CROP  X01 X01_c01.jpg scan_box=299,1989,400,2034 size=700x312 on=G06
2026-12-03 08:47:40 UTC  APPLY  places=30 changed=12 page_sha256=1a788c0ab6e9c32dd56c38c7121903d7874d8dfd3634a856c1ee5e168338331e answers_sha256=011f6447b88f58e37f1ad13a1485fc552b9e15745d4cd544d658e34a788aba74 unknown_commands=0
2026-12-03 08:47:41 UTC  DONE  all conditions hold
```
