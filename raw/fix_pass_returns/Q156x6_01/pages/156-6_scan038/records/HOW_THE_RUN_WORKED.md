# How the run worked: Q156x6_01_156-6_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_01_156-6_038

Page: cote 156-6, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 09:19:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 50 place pictures, 16 `_his` pictures |
| step 2, cut with crop.py | 55 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

50 places listed.

| by choice | places |
|---|---|
| a letter | 35 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 11 |
| STROKE | 33 |

| confidence | places |
|---|---|
| high | 42 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 30 |
| kept, without a close-up | 8 |

Changed without a close-up: X01 (none (G04 x0.74)).

## The log

```
2026-12-03 09:01:30 UTC  PLACES  places=50 pictures=7 his=16 placed_by_map=50
2026-12-03 09:02:55 UTC  CROP  P01 P01_c01.jpg scan_box=465,181,571,264 size=700x548
2026-12-03 09:02:55 UTC  CROP  P02 P02_c01.jpg scan_box=483,264,580,353 size=700x642
2026-12-03 09:02:55 UTC  CROP  P03 P03_c01.jpg scan_box=604,243,860,334 size=700x249
2026-12-03 09:02:55 UTC  CROP  P04 P04_c01.jpg scan_box=1061,259,1207,331 size=700x345
2026-12-03 09:02:55 UTC  CROP  P05 P05_c01.jpg scan_box=631,329,818,401 size=700x270
2026-12-03 09:02:56 UTC  CROP  P06 P06_c01.jpg scan_box=436,458,970,532 size=700x97
2026-12-03 09:02:56 UTC  CROP  P07 P07_c01.jpg scan_box=432,554,516,616 size=700x517
2026-12-03 09:02:56 UTC  CROP  P09 P09_c01.jpg scan_box=911,636,1078,731 size=700x398
2026-12-03 09:02:56 UTC  CROP  P11 P11_c01.jpg scan_box=446,898,525,975 size=700x682
2026-12-03 09:02:56 UTC  CROP  P14 P14_c01.jpg scan_box=1271,846,1555,955 size=700x269
2026-12-03 09:02:56 UTC  CROP  P15 P15_c01.jpg scan_box=644,978,842,1078 size=700x354
2026-12-03 09:02:56 UTC  CROP  P16 P16_c01.jpg scan_box=454,1081,529,1138 size=700x532
2026-12-03 09:02:56 UTC  CROP  P17 P17_c01.jpg scan_box=624,1079,693,1139 size=700x609
2026-12-03 09:02:57 UTC  CROP  P18 P18_c01.jpg scan_box=805,1064,898,1123 size=700x444
2026-12-03 09:02:57 UTC  CROP  P21 P21_c01.jpg scan_box=311,1177,562,1271 size=700x262
2026-12-03 09:02:57 UTC  CROP  P22 P22_c01.jpg scan_box=356,1343,503,1437 size=700x448
2026-12-03 09:02:57 UTC  CROP  P23 P23_c01.jpg scan_box=677,1247,749,1317 size=700x681
2026-12-03 09:02:57 UTC  CROP  P24 P24_c01.jpg scan_box=826,1232,894,1307 size=635x700
2026-12-03 09:02:57 UTC  CROP  P25 P25_c01.jpg scan_box=464,1337,532,1414 size=618x700
2026-12-03 09:02:57 UTC  CROP  P27 P27_c01.jpg scan_box=835,1301,1240,1387 size=700x149
2026-12-03 09:02:58 UTC  CROP  P27 P27_c02.jpg scan_box=1024,1257,1553,1357 size=700x132
2026-12-03 09:02:58 UTC  CROP  P29 P29_c01.jpg scan_box=477,1385,736,1464 size=700x214
2026-12-03 09:02:58 UTC  CROP  P31 P31_c01.jpg scan_box=461,1468,657,1574 size=700x379
2026-12-03 09:02:58 UTC  CROP  P32 P32_c01.jpg scan_box=310,1561,587,1644 size=700x210
2026-12-03 09:02:58 UTC  CROP  P33 P33_c01.jpg scan_box=749,1489,1113,1614 size=700x240
2026-12-03 09:02:58 UTC  CROP  P34 P34_c01.jpg scan_box=1123,1487,1458,1582 size=700x199
2026-12-03 09:02:58 UTC  CROP  P35 P35_c01.jpg scan_box=323,1653,568,1744 size=700x260
2026-12-03 09:02:59 UTC  CROP  P43 P43_c01.jpg scan_box=947,1595,1398,1705 size=700x171
2026-12-03 09:02:59 UTC  CROP  P44 P44_c01.jpg scan_box=945,1683,1091,1778 size=700x455
2026-12-03 09:02:59 UTC  CROP  P45 P45_c01.jpg scan_box=1274,1680,1383,1774 size=700x604
2026-12-03 09:02:59 UTC  CROP  P46 P46_c01.jpg scan_box=645,1736,927,1819 size=700x206
2026-12-03 09:02:59 UTC  CROP  P47 P47_c01.jpg scan_box=934,1736,1111,1819 size=700x328
2026-12-03 09:02:59 UTC  CROP  P48 P48_c01.jpg scan_box=265,1771,786,1899 size=700x172
2026-12-03 09:02:59 UTC  CROP  P49 P49_c01.jpg scan_box=1054,1756,1289,1849 size=700x277
2026-12-03 09:03:00 UTC  CROP  P50 P50_c01.jpg scan_box=610,1871,764,1960 size=700x405
2026-12-03 09:03:00 UTC  CROP  P53 P53_c01.jpg scan_box=389,2245,864,2316 size=700x105
2026-12-03 09:03:00 UTC  CROP  P54 P54_c01.jpg scan_box=751,2148,853,2243 size=700x652
2026-12-03 09:03:00 UTC  CROP  P55 P55_c01.jpg scan_box=1080,2117,1612,2235 size=700x155
2026-12-03 09:03:00 UTC  CROP  P56 P56_c01.jpg scan_box=1137,2253,1614,2335 size=700x120
2026-12-03 09:03:00 UTC  CROP  P58 P58_c01.jpg scan_box=21,514,309,861 size=581x700
2026-12-03 09:03:00 UTC  CROP  P58 P58_c02.jpg scan_box=30,747,332,1042 size=700x684
2026-12-03 09:03:01 UTC  CROP  P59 P59_c01.jpg scan_box=3,926,420,1270 size=700x577 on=page.jpg
2026-12-03 09:03:01 UTC  CROP  P59 P59_c02.jpg scan_box=3,1237,496,1641 size=700x574 on=page.jpg
2026-12-03 09:03:01 UTC  CROP  P60 P60_c01.jpg scan_box=3,1709,548,2025 size=700x406 on=page.jpg
2026-12-03 09:03:01 UTC  CROP  P60 P60_c02.jpg scan_box=531,1601,1143,1829 size=700x261 on=page.jpg
2026-12-03 09:03:01 UTC  CROP  P61 P61_c01.jpg scan_box=6,1995,572,2291 size=700x366
2026-12-03 09:12:09 UTC  CROP  P22 P22_c02.jpg scan_box=286,1270,630,1345 size=700x153
2026-12-03 09:12:09 UTC  CROP  P31 P31_c02.jpg scan_box=815,1424,1111,1528 size=700x246
2026-12-03 09:12:09 UTC  CROP  P44 P44_c02.jpg scan_box=658,1652,983,1729 size=700x166
2026-12-03 09:12:09 UTC  CROP  P45 P45_c02.jpg scan_box=1228,1619,1616,1690 size=700x128
2026-12-03 09:12:09 UTC  CROP  P46 P46_c02.jpg scan_box=462,1723,697,1802 size=700x235
2026-12-03 09:12:09 UTC  CROP  P47 P47_c02.jpg scan_box=1153,1715,1335,1791 size=700x292
2026-12-03 09:12:09 UTC  CROP  P55 P55_c02.jpg scan_box=312,2233,653,2361 size=700x263
2026-12-03 09:12:10 UTC  CROP  P59 P59_c03.jpg scan_box=3,1489,544,1789 size=700x388 on=page.jpg
2026-12-03 09:12:10 UTC  CROP  P48 P48_c02.jpg scan_box=606,1814,718,1873 size=700x369
2026-12-03 09:13:29 UTC  READINGS  places=50 letters=99 seen_sha256=f020bd883e0f4f92bdf4552817cd8d98338b2aa8a7550c73624736d2049d1168
2026-12-03 09:17:50 UTC  APPLY  places=50 changed=13 page_sha256=d180c3cc3e7440c870e6a49f4995a61e83101c71e2d7eac095c368daa241f56b answers_sha256=839fdf792a634ffc0e4d92ee41e2ea5f5c795d7ad35a76b5650dcd76afa930ff unknown_commands=0
2026-12-03 09:17:50 UTC  DONE  all conditions hold
2026-12-03 09:19:10 UTC  DONE  all conditions hold
```
