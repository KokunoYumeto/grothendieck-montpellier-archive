# How the run worked: Q156x7_19_156-7_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_19_156-7_104

Page: cote 156-7, scan 104. Written by tools/done.py from out/progress.log, 2026-12-03 19:49:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 1 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:41:24 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=37
2026-12-03 19:42:30 UTC  CROP  P01 P01_c01.jpg scan_box=729,54,800,125 size=700x700
2026-12-03 19:42:30 UTC  CROP  P03 P03_c01.jpg scan_box=452,144,539,213 size=700x555
2026-12-03 19:42:30 UTC  CROP  P04 P04_c01.jpg scan_box=1383,126,1678,235 size=700x259
2026-12-03 19:42:31 UTC  CROP  P07 P07_c01.jpg scan_box=381,462,551,573 size=700x457
2026-12-03 19:42:31 UTC  CROP  P08 P08_c01.jpg scan_box=582,502,743,563 size=700x265
2026-12-03 19:42:31 UTC  CROP  P11 P11_c01.jpg scan_box=1007,613,1619,721 size=700x124
2026-12-03 19:42:31 UTC  CROP  P16 P16_c01.jpg scan_box=325,792,604,955 size=700x409
2026-12-03 19:42:31 UTC  CROP  P17 P17_c01.jpg scan_box=1396,784,1632,860 size=700x225
2026-12-03 19:42:31 UTC  CROP  P23 P23_c01.jpg scan_box=814,1064,987,1139 size=700x303
2026-12-03 19:42:31 UTC  CROP  P24 P24_c01.jpg scan_box=1216,1045,1485,1115 size=700x182
2026-12-03 19:42:32 UTC  CROP  P25 P25_c01.jpg scan_box=463,1161,670,1249 size=700x298
2026-12-03 19:42:32 UTC  CROP  P26 P26_c01.jpg scan_box=695,1148,946,1220 size=700x201
2026-12-03 19:42:32 UTC  CROP  P27 P27_c01.jpg scan_box=890,1311,1238,1406 size=700x191
2026-12-03 19:42:32 UTC  CROP  P27 P27_c02.jpg scan_box=1427,1294,1644,1383 size=700x287
2026-12-03 19:42:32 UTC  CROP  P28 P28_c01.jpg scan_box=1089,1366,1354,1469 size=700x272
2026-12-03 19:42:32 UTC  CROP  P29 P29_c01.jpg scan_box=1266,1397,1572,1504 size=700x245
2026-12-03 19:42:32 UTC  CROP  P30 P30_c01.jpg scan_box=338,1541,717,1611 size=700x129
2026-12-03 19:42:33 UTC  CROP  P31 P31_c01.jpg scan_box=805,1604,1032,1692 size=700x271
2026-12-03 19:42:33 UTC  CROP  P33 P33_c01.jpg scan_box=1066,1701,1314,1784 size=700x234
2026-12-03 19:42:33 UTC  CROP  P34 P34_c01.jpg scan_box=1355,1694,1448,1767 size=700x549
2026-12-03 19:42:33 UTC  CROP  P35 P35_c01.jpg scan_box=643,1752,949,1872 size=700x275
2026-12-03 19:42:33 UTC  CROP  P35 P35_c02.jpg scan_box=1409,1753,1625,1859 size=700x344
2026-12-03 19:42:33 UTC  CROP  P35 P35_c03.jpg scan_box=364,1874,826,1983 size=700x165
2026-12-03 19:42:33 UTC  CROP  P35 P35_c04.jpg scan_box=623,1969,878,2050 size=700x222
2026-12-03 19:42:34 UTC  CROP  P37 P37_c01.jpg scan_box=680,2153,754,2232 size=656x700
2026-12-03 19:43:28 UTC  READINGS  places=24 letters=45 seen_sha256=7920a66a5e1514b4111eeae2ded16c356a5a72c412902c45a22ca33eecfc05e5
2026-12-03 19:44:22 UTC  CROP  P22 P22_c01.jpg scan_box=937,963,1177,1042 size=700x230
2026-12-03 19:44:22 UTC  CROP  X01 X01_c01.jpg scan_box=730,2206,1113,2267 size=700x111 on=G05
2026-12-03 19:46:16 UTC  CROP-REFUSED  X01 used=27 cap=27
2026-12-03 19:47:49 UTC  CROP  P06 P06_c01.jpg scan_box=834,278,1533,356 size=700x78 on=G01
2026-12-03 19:48:57 UTC  APPLY  places=24 changed=16 page_sha256=2005e924d30cfc4977f6456a8767d07b54dabab1f94b50a1f169e2fad52185c0 answers_sha256=56ed99b639a83b361f7e672f7b5372f09f6e3ac93cd4d37ad12853a8ee330572 unknown_commands=0
2026-12-03 19:48:57 UTC  DONE  all conditions hold
2026-12-03 19:49:24 UTC  DONE  all conditions hold
```
