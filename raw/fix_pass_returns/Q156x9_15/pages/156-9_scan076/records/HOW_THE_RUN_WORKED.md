# How the run worked: Q156x9_15_156-9_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_15_156-9_076

Page: cote 156-9, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 46 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

46 places listed.

| by choice | places |
|---|---|
| a letter | 30 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 7 |
| SKELETON | 13 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 37 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 26 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:13:03 UTC  PLACES  places=46 pictures=4 his=0 placed_by_map=49
2026-12-03 12:15:01 UTC  CROP  P01 P01_c01.jpg scan_box=672,170,954,239 size=700x171
2026-12-03 12:15:01 UTC  CROP  P04 P04_c01.jpg scan_box=640,265,828,333 size=700x253
2026-12-03 12:15:01 UTC  CROP  P05 P05_c01.jpg scan_box=213,399,445,472 size=700x220
2026-12-03 12:15:01 UTC  CROP  P06 P06_c01.jpg scan_box=436,333,705,475 size=700x370
2026-12-03 12:15:01 UTC  CROP  P07 P07_c01.jpg scan_box=1414,372,1486,450 size=646x700
2026-12-03 12:15:02 UTC  CROP  P08 P08_c01.jpg scan_box=1082,298,1651,397 size=700x122
2026-12-03 12:15:02 UTC  CROP  P09 P09_c01.jpg scan_box=226,478,628,601 size=700x214
2026-12-03 12:15:02 UTC  CROP  P10 P10_c01.jpg scan_box=251,586,455,669 size=700x285
2026-12-03 12:15:02 UTC  CROP  P11 P11_c01.jpg scan_box=510,580,637,670 size=700x496
2026-12-03 12:15:02 UTC  CROP  P12 P12_c01.jpg scan_box=648,580,723,628 size=700x448
2026-12-03 12:15:02 UTC  CROP  P13 P13_c01.jpg scan_box=695,672,794,716 size=700x311
2026-12-03 12:15:03 UTC  CROP  P14 P14_c01.jpg scan_box=268,658,451,750 size=700x352
2026-12-03 12:15:03 UTC  CROP  P15 P15_c01.jpg scan_box=528,663,664,725 size=700x319
2026-12-03 12:15:03 UTC  CROP  P16 P16_c01.jpg scan_box=815,633,976,714 size=700x352
2026-12-03 12:15:03 UTC  CROP  P17 P17_c01.jpg scan_box=634,655,1122,788 size=700x191
2026-12-03 12:15:03 UTC  CROP  P17 P17_c02.jpg scan_box=1095,622,1660,747 size=700x155
2026-12-03 12:15:03 UTC  CROP  P18 P18_c01.jpg scan_box=1225,706,1308,785 size=700x666
2026-12-03 12:15:03 UTC  CROP  P19 P19_c01.jpg scan_box=623,739,896,839 size=700x256
2026-12-03 12:15:04 UTC  CROP  P20 P20_c01.jpg scan_box=756,808,913,900 size=700x410
2026-12-03 12:15:04 UTC  CROP  P22 P22_c01.jpg scan_box=517,922,1173,1003 size=700x86
2026-12-03 12:15:04 UTC  CROP  P23 P23_c01.jpg scan_box=735,995,909,1074 size=700x318
2026-12-03 12:15:04 UTC  CROP  P24 P24_c01.jpg scan_box=961,981,1039,1067 size=635x700
2026-12-03 12:15:04 UTC  CROP  P25 P25_c01.jpg scan_box=623,1226,985,1309 size=700x160
2026-12-03 12:15:04 UTC  CROP  P26 P26_c01.jpg scan_box=622,1337,994,1439 size=700x192
2026-12-03 12:15:05 UTC  CROP  P26 P26_c02.jpg scan_box=1020,1297,1246,1431 size=700x415
2026-12-03 12:15:05 UTC  CROP  P27 P27_c01.jpg scan_box=609,1429,792,1538 size=700x417
2026-12-03 12:15:05 UTC  CROP  P30 P30_c01.jpg scan_box=1251,1459,1536,1573 size=700x280
2026-12-03 12:15:05 UTC  CROP  P32 P32_c01.jpg scan_box=355,1641,903,1766 size=700x160
2026-12-03 12:15:05 UTC  CROP  P32 P32_c02.jpg scan_box=884,1604,1529,1714 size=700x119
2026-12-03 12:15:05 UTC  CROP  P33 P33_c01.jpg scan_box=469,1702,726,1800 size=700x267
2026-12-03 12:15:06 UTC  CROP  P34 P34_c01.jpg scan_box=1015,1681,1585,1778 size=700x119
2026-12-03 12:15:06 UTC  CROP  P35 P35_c01.jpg scan_box=937,1729,1304,1828 size=700x189
2026-12-03 12:15:06 UTC  CROP  P36 P36_c01.jpg scan_box=616,1810,1031,1894 size=700x142
2026-12-03 12:15:06 UTC  CROP  P37 P37_c01.jpg scan_box=1027,1805,1473,1886 size=700x127 on=G04
2026-12-03 12:15:06 UTC  CROP  P40 P40_c01.jpg scan_box=816,2074,1206,2167 size=700x167
2026-12-03 12:15:06 UTC  CROP  P41 P41_c01.jpg scan_box=250,2135,667,2259 size=700x208
2026-12-03 12:15:06 UTC  CROP  P42 P42_c01.jpg scan_box=715,2103,976,2227 size=700x333
2026-12-03 12:15:07 UTC  CROP  P44 P44_c01.jpg scan_box=1041,2132,1159,2239 size=700x635
2026-12-03 12:15:07 UTC  CROP  P45 P45_c01.jpg scan_box=1139,2140,1345,2240 size=700x340
2026-12-03 12:15:07 UTC  CROP  P46 P46_c01.jpg scan_box=1424,2147,1668,2295 size=700x425 on=page.jpg
2026-12-03 12:15:07 UTC  CROP  P48 P48_c01.jpg scan_box=970,2207,1408,2309 size=700x163
2026-12-03 12:15:07 UTC  CROP  P49 P49_c01.jpg scan_box=1402,2212,1571,2311 size=700x410
2026-12-03 12:15:07 UTC  CROP  P51 P51_c01.jpg scan_box=11,694,261,893 size=700x557 on=G02
2026-12-03 12:15:08 UTC  CROP  P52 P52_c01.jpg scan_box=17,1843,312,2064 size=700x524 on=G03
2026-12-03 12:16:37 UTC  CROP  P19 P19_c02.jpg scan_box=1394,676,1668,820 size=700x368
2026-12-03 12:16:37 UTC  CROP  P36 P36_c02.jpg scan_box=1296,1727,1557,1811 size=700x225
2026-12-03 12:16:37 UTC  CROP  P17 P17_c03.jpg scan_box=806,666,1268,741 size=700x114
2026-12-03 12:16:37 UTC  CROP  P13 P13_c02.jpg scan_box=267,644,452,755 size=700x420 on=G01
2026-12-03 12:19:00 UTC  READINGS  places=46 letters=89 seen_sha256=f9faa347803a32897145a31991c62647b7f69e729cd316f332fd08a79d2c26fc
2026-12-03 12:21:49 UTC  CROP  P12 P12_c02.jpg scan_box=1306,697,1398,765 size=700x517 on=G02
2026-12-03 12:21:49 UTC  CROP  P36 P36_c03.jpg scan_box=218,1824,546,1942 size=700x252 on=G04
2026-12-03 12:21:49 UTC  CROP  X01 X01_c01.jpg scan_box=508,578,553,640 size=508x700 on=G01
2026-12-03 12:27:34 UTC  APPLY  places=46 changed=15 page_sha256=b9ad9427aa471171444b61c484d29fc58f010eeed0921f1d5b5caf22862980f9 answers_sha256=9e40db807b94c55f54fde178c27f6e467b90352e299d33d3abce9c082b8e673c unknown_commands=0
2026-12-03 12:27:35 UTC  DONE  all conditions hold
2026-12-03 12:28:08 UTC  DONE  all conditions hold
```
