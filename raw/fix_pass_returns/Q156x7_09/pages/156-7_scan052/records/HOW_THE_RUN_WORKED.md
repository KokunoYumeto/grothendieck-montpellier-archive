# How the run worked: Q156x7_09_156-7_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_09_156-7_052

Page: cote 156-7, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 09:31:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 13 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 7 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 13 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:59:22 UTC  PLACES  places=33 pictures=9 his=5 placed_by_map=23
2026-12-03 09:00:51 UTC  CROP  P01 P01_c01.jpg scan_box=1442,183,1622,283 size=700x389
2026-12-03 09:00:52 UTC  CROP  P02 P02_c01.jpg scan_box=968,448,1334,557 size=700x208
2026-12-03 09:00:52 UTC  CROP  P03 P03_c01.jpg scan_box=241,602,663,715 size=700x187
2026-12-03 09:00:52 UTC  CROP  P04 P04_c01.jpg scan_box=339,700,557,786 size=700x276
2026-12-03 09:00:52 UTC  CROP  P06 P06_c01.jpg scan_box=1486,668,1647,756 size=700x383
2026-12-03 09:00:52 UTC  CROP  P07 P07_c01.jpg scan_box=244,785,421,857 size=700x285
2026-12-03 09:00:52 UTC  CROP  P08 P08_c01.jpg scan_box=246,836,412,919 size=700x350
2026-12-03 09:00:52 UTC  CROP  P09 P09_c01.jpg scan_box=251,887,657,991 size=700x179
2026-12-03 09:00:53 UTC  CROP  P10 P10_c01.jpg scan_box=1051,945,1297,1026 size=700x230
2026-12-03 09:00:53 UTC  CROP  P10 P10_c02.jpg scan_box=1352,935,1653,1009 size=700x172
2026-12-03 09:00:53 UTC  CROP  P11 P11_c01.jpg scan_box=941,998,1655,1080 size=700x80
2026-12-03 09:00:53 UTC  CROP  P12 P12_c01.jpg scan_box=452,1053,811,1141 size=700x172
2026-12-03 09:00:53 UTC  CROP  P13 P13_c01.jpg scan_box=821,1137,1327,1207 size=700x97
2026-12-03 09:00:53 UTC  CROP  P14 P14_c01.jpg scan_box=613,1224,765,1307 size=700x382
2026-12-03 09:00:53 UTC  CROP  P16 P16_c01.jpg scan_box=846,1397,1040,1466 size=700x249
2026-12-03 09:00:54 UTC  CROP  P17 P17_c01.jpg scan_box=957,1460,1085,1522 size=700x339
2026-12-03 09:00:54 UTC  CROP  P19 P19_c01.jpg scan_box=1245,1684,1588,1761 size=700x157
2026-12-03 09:00:54 UTC  CROP  P20 P20_c01.jpg scan_box=691,1761,928,1834 size=700x216
2026-12-03 09:00:54 UTC  CROP  P21 P21_c01.jpg scan_box=673,2249,826,2345 size=700x439 on=G07
2026-12-03 09:00:54 UTC  CROP  P21 P21_c02.jpg scan_box=1225,2268,1659,2347 size=700x127 on=G07
2026-12-03 09:00:54 UTC  CROP  P22 P22_c01.jpg scan_box=1124,1803,1649,1885 size=700x109
2026-12-03 09:00:54 UTC  CROP  P23 P23_c01.jpg scan_box=542,1981,1253,2058 size=700x76
2026-12-03 09:00:54 UTC  CROP  P23 P23_c02.jpg scan_box=1260,2019,1573,2118 size=700x221
2026-12-03 09:00:55 UTC  CROP  P24 P24_c01.jpg scan_box=34,820,280,954 size=700x381 on=G02
2026-12-03 09:00:55 UTC  CROP  P25 P25_c01.jpg scan_box=24,959,253,1096 size=700x419
2026-12-03 09:00:55 UTC  CROP  P26 P26_c01.jpg scan_box=27,1045,243,1218 size=700x561
2026-12-03 09:00:55 UTC  CROP  P27 P27_c01.jpg scan_box=29,1146,258,1332 size=700x569
2026-12-03 09:00:55 UTC  CROP  P28 P28_c01.jpg scan_box=32,1234,279,1448 size=700x606
2026-12-03 09:00:55 UTC  CROP  P29 P29_c01.jpg scan_box=23,1417,313,1728 size=653x700
2026-12-03 09:00:55 UTC  CROP  P30 P30_c01.jpg scan_box=1165,1575,1651,1692 size=700x169 on=G05
2026-12-03 09:00:56 UTC  CROP  P31 P31_c01.jpg scan_box=28,1709,277,1909 size=700x562
2026-12-03 09:00:56 UTC  CROP  P32 P32_c01.jpg scan_box=28,1837,284,2009 size=700x470
2026-12-03 09:00:56 UTC  CROP  P33 P33_c01.jpg scan_box=30,2013,286,2199 size=700x509
2026-12-03 09:00:56 UTC  CROP  P34 P34_c01.jpg scan_box=297,2000,563,2272 size=685x700 on=G07
2026-12-03 09:02:03 UTC  CROP  P34 P34_c02.jpg scan_box=20,2026,606,2356 size=700x394 on=page.jpg
2026-12-03 09:02:03 UTC  CROP  P21 P21_c03.jpg scan_box=1227,2287,1661,2361 size=700x119 on=G07
2026-12-03 09:02:03 UTC  CROP  P10 P10_c03.jpg scan_box=243,970,694,1058 size=700x137
2026-12-03 09:02:03 UTC  CROP  P15 P15_c01.jpg scan_box=591,1326,856,1415 size=700x235
2026-12-03 09:02:04 UTC  CROP  P05 P05_c01.jpg scan_box=1302,651,1545,760 size=700x314
2026-12-03 09:14:00 UTC  READINGS  places=33 letters=63 seen_sha256=b699aaf40ecb59db81ee4ae94a396f1866cf745b7f4394161070bdcfe7587851
2026-12-03 09:14:50 UTC  CROP  P21 P21_c04.jpg scan_box=1000,2290,1080,2347 size=700x499 on=G07
2026-12-03 09:14:50 UTC  CROP  P34 P34_c03.jpg scan_box=184,2255,317,2352 size=700x511 on=page.jpg
2026-12-03 09:17:14 UTC  APPLY  places=33 changed=17 page_sha256=9f37baa814b8cf7d4358cda371e2ed3aa700eea33af90fbed94695aaa6c7ea14 answers_sha256=376cb6f22533d73854042cd4d71cce06d3649ac9480874d6a799cf782ce6b833 unknown_commands=0
2026-12-03 09:17:14 UTC  DONE  all conditions hold
2026-12-03 09:31:38 UTC  DONE  all conditions hold
```
