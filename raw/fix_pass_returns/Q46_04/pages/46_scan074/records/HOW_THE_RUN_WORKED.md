# How the run worked: Q46_04_46_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_04_46_074

Page: cote 46, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:12:47 UTC  PLACES  places=29 pictures=9 his=0 placed_by_map=33
2026-12-03 12:14:21 UTC  CROP  P03 P03_c01.jpg scan_box=381,283,468,353 size=700x563
2026-12-03 12:14:21 UTC  CROP  P04 P04_c01.jpg scan_box=607,291,719,354 size=700x394
2026-12-03 12:14:21 UTC  CROP  P05 P05_c01.jpg scan_box=1324,283,1429,343 size=700x400
2026-12-03 12:14:21 UTC  CROP  P07 P07_c01.jpg scan_box=989,347,1616,457 size=700x123
2026-12-03 12:14:21 UTC  CROP  P08 P08_c01.jpg scan_box=1286,331,1624,402 size=700x147
2026-12-03 12:14:22 UTC  CROP  P09 P09_c01.jpg scan_box=1406,456,1591,546 size=700x341
2026-12-03 12:14:22 UTC  CROP  P10 P10_c01.jpg scan_box=600,586,835,668 size=700x244
2026-12-03 12:14:22 UTC  CROP  P11 P11_c01.jpg scan_box=980,562,1648,671 size=700x114
2026-12-03 12:14:22 UTC  CROP  P12 P12_c01.jpg scan_box=425,712,965,800 size=700x114
2026-12-03 12:14:22 UTC  CROP  P12 P12_c02.jpg scan_box=972,712,1305,793 size=700x170
2026-12-03 12:14:22 UTC  CROP  P14 P14_c01.jpg scan_box=854,887,1552,1011 size=700x124
2026-12-03 12:14:22 UTC  CROP  P15 P15_c01.jpg scan_box=1352,1048,1482,1154 size=700x571
2026-12-03 12:14:23 UTC  CROP  P16 P16_c01.jpg scan_box=884,1132,1321,1212 size=700x128
2026-12-03 12:14:23 UTC  CROP  P17 P17_c01.jpg scan_box=1121,1164,1384,1265 size=700x269
2026-12-03 12:14:23 UTC  CROP  P18 P18_c01.jpg scan_box=1400,1146,1613,1254 size=700x355
2026-12-03 12:14:23 UTC  CROP  P21 P21_c01.jpg scan_box=424,1615,580,1691 size=700x341
2026-12-03 12:14:23 UTC  CROP  P23 P23_c01.jpg scan_box=1158,1592,1469,1682 size=700x203
2026-12-03 12:15:25 UTC  CROP  P19 P19_c01.jpg scan_box=1027,1493,1288,1582 size=700x239
2026-12-03 12:15:25 UTC  CROP  P24 P24_c01.jpg scan_box=603,1810,886,1891 size=700x200
2026-12-03 12:15:26 UTC  CROP  P25 P25_c01.jpg scan_box=903,1804,1296,1896 size=700x164
2026-12-03 12:15:26 UTC  CROP  P26 P26_c01.jpg scan_box=949,1882,1574,1961 size=700x88
2026-12-03 12:15:26 UTC  CROP  P27 P27_c01.jpg scan_box=439,1923,935,2007 size=700x119
2026-12-03 12:15:26 UTC  CROP  P28 P28_c01.jpg scan_box=450,1981,1006,2047 size=700x83
2026-12-03 12:15:26 UTC  CROP  P29 P29_c01.jpg scan_box=481,2023,742,2091 size=700x182
2026-12-03 12:15:26 UTC  CROP  P30 P30_c01.jpg scan_box=1017,2008,1334,2089 size=700x179
2026-12-03 12:15:27 UTC  CROP  P31 P31_c01.jpg scan_box=465,2051,561,2147 size=700x700
2026-12-03 12:15:27 UTC  CROP  P32 P32_c01.jpg scan_box=577,2060,1392,2126 size=700x57
2026-12-03 12:15:27 UTC  CROP  P33 P33_c01.jpg scan_box=732,2101,1044,2245 size=700x323 on=G06
2026-12-03 12:15:27 UTC  CROP  P33 P33_c02.jpg scan_box=743,2306,905,2392 size=700x372
2026-12-03 12:15:27 UTC  CROP  P33 P33_c03.jpg scan_box=1155,2296,1342,2375 size=700x296
2026-12-03 12:15:27 UTC  CROP  P34 P34_c01.jpg scan_box=69,1268,405,1565 size=700x619
2026-12-03 12:15:27 UTC  CROP  P35 P35_c01.jpg scan_box=87,1996,493,2276 size=700x483
2026-12-03 12:15:28 UTC  CROP  P35 P35_c02.jpg scan_box=80,2233,460,2396 size=700x300
2026-12-03 12:17:29 UTC  READINGS  places=29 letters=57 seen_sha256=c28a39bbc766b495aca17c72008d7730b180a8f90566a39e91494d41d83e7215
2026-12-03 12:21:48 UTC  CROP  X01 X01_c01.jpg scan_box=471,2073,873,2137 size=700x111 on=G06
2026-12-03 12:21:49 UTC  CROP  X02 X02_c01.jpg scan_box=1282,1382,1431,1479 size=700x456 on=G04
2026-12-03 12:29:39 UTC  APPLY  places=29 changed=19 page_sha256=26d8c49c0f0d784951f1d6bafa979f316a41876e055e112eab570c72445c916f answers_sha256=5b160032560aebdb051030d1203aedf645075782fd4b2f56dee052d9bbd97c18 unknown_commands=0
2026-12-03 12:29:39 UTC  DONE  all conditions hold
2026-12-03 12:31:03 UTC  APPLY  places=29 changed=19 page_sha256=26d8c49c0f0d784951f1d6bafa979f316a41876e055e112eab570c72445c916f answers_sha256=eaa90509eb309c45ced6436cd2c66a6070d4946c0786b9c9ea7bd8a7270b7496 unknown_commands=0
2026-12-03 12:31:03 UTC  DONE  all conditions hold
2026-12-03 12:32:42 UTC  DONE  all conditions hold
```
