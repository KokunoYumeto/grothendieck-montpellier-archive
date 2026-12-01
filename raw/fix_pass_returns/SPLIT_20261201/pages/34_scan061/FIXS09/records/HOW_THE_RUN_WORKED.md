# How the run worked: FIXS09_34_061

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_061

Page: cote 34, scan 61. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| PLAIN | 12 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 30 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:54:40 UTC  PLACES  places=41 pictures=5 his=0 placed_by_map=0
2026-12-01 10:55:41 UTC  CROP  P01 P01_c01.jpg scan_box=412,45,718,240 size=700x446 on=page.jpg
2026-12-01 10:55:41 UTC  CROP  P01 P01_c02.jpg scan_box=767,38,1130,176 size=700x266 on=page.jpg
2026-12-01 10:55:42 UTC  CROP  P01 P01_c03.jpg scan_box=438,171,748,267 size=700x217 on=page.jpg
2026-12-01 10:55:42 UTC  CROP  P02 P02_c01.jpg scan_box=444,356,622,431 size=700x295
2026-12-01 10:55:43 UTC  CROP  P03 P03_c01.jpg scan_box=947,348,1047,432 size=700x588
2026-12-01 10:55:44 UTC  CROP  P04 P04_c01.jpg scan_box=1213,358,1343,449 size=700x490
2026-12-01 10:55:45 UTC  CROP  P05 P05_c01.jpg scan_box=1547,347,1635,425 size=700x620
2026-12-01 10:55:45 UTC  CROP  P06 P06_c01.jpg scan_box=1216,399,1490,511 size=700x286
2026-12-01 10:55:46 UTC  CROP  P07 P07_c01.jpg scan_box=748,570,1014,649 size=700x208
2026-12-01 10:55:47 UTC  CROP  P08 P08_c01.jpg scan_box=1029,577,1113,645 size=700x567
2026-12-01 10:55:47 UTC  CROP  P09 P09_c01.jpg scan_box=911,660,1177,740 size=700x211
2026-12-01 10:55:48 UTC  CROP  P10 P10_c01.jpg scan_box=919,702,1512,818 size=700x137
2026-12-01 10:55:49 UTC  CROP  P11 P11_c01.jpg scan_box=1324,730,1466,838 size=700x532
2026-12-01 10:55:49 UTC  CROP  P12 P12_c01.jpg scan_box=296,864,468,964 size=700x407
2026-12-01 10:55:50 UTC  CROP  P13 P13_c01.jpg scan_box=751,839,925,941 size=700x410
2026-12-01 10:55:52 UTC  CROP  P14 P14_c01.jpg scan_box=277,974,678,1066 size=700x161
2026-12-01 10:55:54 UTC  CROP  P15 P15_c01.jpg scan_box=722,948,990,1040 size=700x240
2026-12-01 10:55:54 UTC  CROP  P16 P16_c01.jpg scan_box=1011,964,1112,1032 size=700x471
2026-12-01 10:55:55 UTC  CROP  P17 P17_c01.jpg scan_box=1148,926,1428,1016 size=700x225
2026-12-01 10:55:55 UTC  CROP  P18 P18_c01.jpg scan_box=284,1096,408,1159 size=700x356
2026-12-01 10:55:56 UTC  CROP  P19 P19_c01.jpg scan_box=433,1089,559,1150 size=700x339
2026-12-01 10:55:56 UTC  CROP  P20 P20_c01.jpg scan_box=1344,1022,1470,1098 size=700x422
2026-12-01 10:55:57 UTC  CROP  P21 P21_c01.jpg scan_box=268,1154,563,1226 size=700x171
2026-12-01 10:55:57 UTC  CROP  P22 P22_c01.jpg scan_box=530,1094,691,1188 size=700x409
2026-12-01 10:55:58 UTC  CROP  P23 P23_c01.jpg scan_box=761,1110,996,1179 size=700x206
2026-12-01 10:55:59 UTC  CROP  P24 P24_c01.jpg scan_box=594,1248,854,1318 size=700x188
2026-12-01 10:56:00 UTC  CROP  P25 P25_c01.jpg scan_box=934,1235,1086,1305 size=700x322
2026-12-01 10:56:01 UTC  CROP  P26 P26_c01.jpg scan_box=596,1401,799,1468 size=700x231
2026-12-01 10:56:01 UTC  CROP  P27 P27_c01.jpg scan_box=1168,1361,1255,1435 size=700x595
2026-12-01 10:56:02 UTC  CROP  P28 P28_c01.jpg scan_box=1190,1425,1504,1493 size=700x152
2026-12-01 10:56:02 UTC  CROP  P29 P29_c01.jpg scan_box=249,1557,841,1712 size=700x183
2026-12-01 10:56:03 UTC  CROP  P30 P30_c01.jpg scan_box=1235,1557,1645,1639 size=700x140
2026-12-01 10:56:04 UTC  CROP  P31 P31_c01.jpg scan_box=245,1687,621,1811 size=700x231
2026-12-01 10:56:04 UTC  CROP  P32 P32_c01.jpg scan_box=620,1692,1030,1801 size=700x186
2026-12-01 10:56:05 UTC  CROP  P33 P33_c01.jpg scan_box=1008,1657,1179,1792 size=700x553
2026-12-01 10:56:06 UTC  CROP  P34 P34_c01.jpg scan_box=466,1844,1074,1963 size=700x137
2026-12-01 10:56:08 UTC  CROP  P35 P35_c01.jpg scan_box=1344,1861,1661,1944 size=700x183
2026-12-01 10:56:09 UTC  CROP  P36 P36_c01.jpg scan_box=501,1960,661,2032 size=700x315
2026-12-01 10:56:11 UTC  CROP  P37 P37_c01.jpg scan_box=845,1941,1178,2012 size=700x149
2026-12-01 10:56:12 UTC  CROP  P38 P38_c01.jpg scan_box=1243,2010,1370,2089 size=700x435
2026-12-01 10:56:12 UTC  CROP  P39 P39_c01.jpg scan_box=1509,2055,1592,2120 size=700x548
2026-12-01 10:56:13 UTC  CROP  P40 P40_c01.jpg scan_box=49,1772,173,1889 size=700x660 on=G05
2026-12-01 10:56:14 UTC  CROP  P41 P41_c01.jpg scan_box=50,1852,165,1950 size=700x597 on=G05
2026-12-01 10:57:46 UTC  READINGS  places=41 letters=72 seen_sha256=349be7c0c023f32fdf9979c46f1d7514ce4fea439450d2bf0fcd2b548276e3d0
2026-12-01 10:58:40 UTC  CROP  P21 P21_c02.jpg scan_box=245,1156,324,1238 size=674x700
2026-12-01 10:58:42 UTC  CROP  P35 P35_c02.jpg scan_box=1555,1857,1674,1949 size=700x541
2026-12-01 10:58:42 UTC  CROP  P30 P30_c02.jpg scan_box=1317,1566,1645,1639 size=700x156
2026-12-01 11:00:13 UTC  APPLY  places=41 changed=15 page_sha256=f7363cfda6bdb5e2e793554768a3a7ab8ee42ecad94c7a043f62cd85b65305de answers_sha256=49fd86ec303856d30221ea87f0a0ae673027c882ffbadf686a97be86639096d3 unknown_commands=0
2026-12-01 11:00:15 UTC  DONE  all conditions hold
2026-12-01 15:18:07 UTC  DONE  all conditions hold
```
