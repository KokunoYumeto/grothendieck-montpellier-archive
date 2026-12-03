# How the run worked: Q156x6_03_156-6_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_03_156-6_045

Page: cote 156-6, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 11:56:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 22 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:49:12 UTC  PLACES  places=31 pictures=5 his=10 placed_by_map=39
2026-12-03 11:50:35 UTC  CROP  P01 P01_c01.jpg scan_box=544,165,806,237 size=700x192
2026-12-03 11:50:35 UTC  CROP  P01 P01_c02.jpg scan_box=879,160,979,241 size=700x567
2026-12-03 11:50:35 UTC  CROP  P04 P04_c01.jpg scan_box=739,302,850,375 size=700x460
2026-12-03 11:50:35 UTC  CROP  P08 P08_c01.jpg scan_box=627,483,723,551 size=700x496
2026-12-03 11:50:35 UTC  CROP  P11 P11_c01.jpg scan_box=813,756,927,830 size=700x454
2026-12-03 11:50:36 UTC  CROP  P13 P13_c01.jpg scan_box=886,977,986,1033 size=700x392
2026-12-03 11:50:36 UTC  CROP  P14 P14_c01.jpg scan_box=512,1070,749,1161 size=700x269
2026-12-03 11:50:36 UTC  CROP  P15 P15_c01.jpg scan_box=1002,1068,1255,1163 size=700x263
2026-12-03 11:50:36 UTC  CROP  P16 P16_c01.jpg scan_box=344,1197,472,1262 size=700x355
2026-12-03 11:50:36 UTC  CROP  P17 P17_c01.jpg scan_box=1458,1159,1573,1235 size=700x463
2026-12-03 11:50:36 UTC  CROP  P20 P20_c01.jpg scan_box=1410,1261,1492,1330 size=700x589
2026-12-03 11:50:36 UTC  CROP  P21 P21_c01.jpg scan_box=894,1370,1086,1445 size=700x273
2026-12-03 11:50:37 UTC  CROP  P21 P21_c02.jpg scan_box=1303,1375,1508,1445 size=700x239
2026-12-03 11:50:37 UTC  CROP  P22 P22_c01.jpg scan_box=499,1431,581,1492 size=700x521
2026-12-03 11:50:37 UTC  CROP  P23 P23_c01.jpg scan_box=996,1478,1215,1566 size=700x281
2026-12-03 11:50:37 UTC  CROP  P23 P23_c02.jpg scan_box=1421,1463,1607,1559 size=700x361
2026-12-03 11:51:04 UTC  CROP  P25 P25_c01.jpg scan_box=859,1636,1105,1714 size=700x222
2026-12-03 11:51:04 UTC  CROP  P26 P26_c01.jpg scan_box=492,1720,618,1794 size=700x411
2026-12-03 11:51:05 UTC  CROP  P27 P27_c01.jpg scan_box=663,1731,789,1786 size=700x306
2026-12-03 11:51:05 UTC  CROP  P28 P28_c01.jpg scan_box=635,1791,860,1858 size=700x208
2026-12-03 11:51:05 UTC  CROP  P29 P29_c01.jpg scan_box=1082,1767,1299,1842 size=700x242
2026-12-03 11:51:05 UTC  CROP  P30 P30_c01.jpg scan_box=345,1864,665,1967 size=700x225
2026-12-03 11:51:05 UTC  CROP  P31 P31_c01.jpg scan_box=460,1950,1009,2015 size=700x83
2026-12-03 11:51:05 UTC  CROP  P32 P32_c01.jpg scan_box=936,1841,1004,1910 size=690x700
2026-12-03 11:51:05 UTC  CROP  P33 P33_c01.jpg scan_box=1019,1853,1233,1937 size=700x275
2026-12-03 11:51:06 UTC  CROP  P34 P34_c01.jpg scan_box=744,1976,834,2037 size=700x474
2026-12-03 11:51:06 UTC  CROP  P35 P35_c01.jpg scan_box=966,1945,1072,2018 size=700x482
2026-12-03 11:51:06 UTC  CROP  P36 P36_c01.jpg scan_box=1469,1926,1647,2000 size=700x291
2026-12-03 11:51:06 UTC  CROP  P37 P37_c01.jpg scan_box=603,2119,849,2192 size=700x208
2026-12-03 11:51:06 UTC  CROP  P38 P38_c01.jpg scan_box=1492,2078,1576,2143 size=700x542
2026-12-03 11:51:06 UTC  CROP  P39 P39_c01.jpg scan_box=1385,2230,1616,2306 size=700x230
2026-12-03 11:52:22 UTC  READINGS  places=31 letters=59 seen_sha256=b8afa4847ab5db7163383706a99acf13fd6d8ef26ed74002f8ed22b5b4f3c867
2026-12-03 11:54:03 UTC  CROP  P23 P23_c03.jpg scan_box=296,1498,441,1578 size=700x386
2026-12-03 11:54:03 UTC  CROP  P30 P30_c02.jpg scan_box=409,1904,487,1966 size=700x556
2026-12-03 11:54:03 UTC  CROP  X01 X01_c01.jpg scan_box=1402,1847,1587,1925 size=700x295 on=G04
2026-12-03 11:56:39 UTC  APPLY  places=31 changed=6 page_sha256=86fb3ea53dd3a1410ba7fb570bae887dee06752f64f4182cc49ee617283933c0 answers_sha256=8fd4bedc730b748de64af83dbb21f68eb8999120c85f53865a52303633f1b648 unknown_commands=0
2026-12-03 11:56:40 UTC  DONE  all conditions hold
```
