# How the run worked: FIXA10_43_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_061

Page: cote 43, scan 61. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 50 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:25:33 UTC  PLACES  places=29 pictures=8 his=0 placed_by_map=0
2026-12-01 10:26:01 UTC  CROP  P01 P01_c01.jpg scan_box=202,102,294,185 size=700x632
2026-12-01 10:26:01 UTC  CROP  P02 P02_c01.jpg scan_box=884,132,999,183 size=700x310
2026-12-01 10:26:01 UTC  CROP  P03 P03_c01.jpg scan_box=421,255,567,311 size=700x268
2026-12-01 10:26:01 UTC  CROP  P04 P04_c01.jpg scan_box=430,342,780,392 size=700x100 on=G03
2026-12-01 10:26:01 UTC  CROP  P04 P04_c02.jpg scan_box=571,391,690,417 size=700x153 on=G03
2026-12-01 10:26:01 UTC  CROP  P05 P05_c01.jpg scan_box=814,343,1007,403 size=700x218 on=G03
2026-12-01 10:26:14 UTC  CROP  P02 P02_c02.jpg scan_box=817,128,1004,189 size=700x228
2026-12-01 10:26:14 UTC  CROP  P06 P06_c01.jpg scan_box=408,398,706,490 size=700x216
2026-12-01 10:26:14 UTC  CROP  P07 P07_c01.jpg scan_box=583,510,693,556 size=700x293
2026-12-01 10:26:14 UTC  CROP  P08 P08_c01.jpg scan_box=992,510,1191,557 size=700x165
2026-12-01 10:26:14 UTC  CROP  P09 P09_c01.jpg scan_box=1218,505,1392,561 size=700x225
2026-12-01 10:26:14 UTC  CROP  P10 P10_c01.jpg scan_box=603,644,951,718 size=700x149 on=G04
2026-12-01 10:26:14 UTC  CROP  P10 P10_c02.jpg scan_box=1030,645,1272,720 size=700x217 on=G04
2026-12-01 10:26:15 UTC  CROP  P10 P10_c03.jpg scan_box=612,731,963,811 size=700x160 on=G04
2026-12-01 10:26:15 UTC  CROP  P10 P10_c04.jpg scan_box=979,737,1282,814 size=700x178 on=G04
2026-12-01 10:26:27 UTC  CROP  P11 P11_c01.jpg scan_box=553,834,824,891 size=700x147
2026-12-01 10:26:27 UTC  CROP  P11 P11_c02.jpg scan_box=810,832,994,969 size=700x521
2026-12-01 10:26:27 UTC  CROP  P12 P12_c01.jpg scan_box=620,969,965,1072 size=700x209 on=G05
2026-12-01 10:26:27 UTC  CROP  P13 P13_c01.jpg scan_box=699,1085,766,1130 size=700x470
2026-12-01 10:26:27 UTC  CROP  P14 P14_c01.jpg scan_box=828,1095,904,1137 size=700x387
2026-12-01 10:26:27 UTC  CROP  P15 P15_c01.jpg scan_box=677,1158,1098,1255 size=700x161 on=page.jpg
2026-12-01 10:26:28 UTC  CROP  P15 P15_c02.jpg scan_box=1036,1162,1358,1270 size=700x235 on=page.jpg
2026-12-01 10:26:28 UTC  CROP  P15 P15_c03.jpg scan_box=688,1250,937,1411 size=700x453 on=page.jpg
2026-12-01 10:26:28 UTC  CROP  P15 P15_c04.jpg scan_box=1055,1243,1404,1430 size=700x375 on=page.jpg
2026-12-01 10:26:40 UTC  CROP  P15 P15_c05.jpg scan_box=707,1319,953,1415 size=700x273 on=page.jpg
2026-12-01 10:26:40 UTC  CROP  P15 P15_c06.jpg scan_box=956,1331,1041,1396 size=700x535 on=page.jpg
2026-12-01 10:26:40 UTC  CROP  P16 P16_c01.jpg scan_box=554,1594,811,1702 size=700x294 on=page.jpg
2026-12-01 10:26:40 UTC  CROP  P16 P16_c02.jpg scan_box=814,1594,1018,1694 size=700x343 on=page.jpg
2026-12-01 10:26:40 UTC  CROP  P16 P16_c03.jpg scan_box=1178,1614,1343,1706 size=700x390 on=page.jpg
2026-12-01 10:26:40 UTC  CROP  P17 P17_c01.jpg scan_box=240,1718,347,1779 size=700x399 on=G07
2026-12-01 10:26:40 UTC  CROP  P18 P18_c01.jpg scan_box=593,1797,707,1863 size=700x405
2026-12-01 10:26:40 UTC  CROP  P19 P19_c01.jpg scan_box=375,1878,544,1939 size=700x253
2026-12-01 10:26:40 UTC  CROP  P20 P20_c01.jpg scan_box=837,1864,1035,1927 size=700x223
2026-12-01 10:26:57 UTC  CROP  P21 P21_c01.jpg scan_box=539,1956,613,2003 size=700x445
2026-12-01 10:26:57 UTC  CROP  P22 P22_c01.jpg scan_box=764,1951,938,2006 size=700x221
2026-12-01 10:26:57 UTC  CROP  P23 P23_c01.jpg scan_box=1069,1934,1317,2001 size=700x189
2026-12-01 10:26:57 UTC  CROP  P23 P23_c02.jpg scan_box=1151,1919,1653,1970 size=700x71
2026-12-01 10:26:57 UTC  CROP  P24 P24_c01.jpg scan_box=639,2006,837,2066 size=700x212 on=G08
2026-12-01 10:26:57 UTC  CROP  P24 P24_c02.jpg scan_box=845,2006,1065,2068 size=700x197 on=G08
2026-12-01 10:26:57 UTC  CROP  P25 P25_c01.jpg scan_box=423,2074,533,2126 size=700x331
2026-12-01 10:26:57 UTC  CROP  P26 P26_c01.jpg scan_box=663,2062,922,2120 size=700x157
2026-12-01 10:26:57 UTC  CROP  P27 P27_c01.jpg scan_box=1306,2070,1602,2121 size=700x121
2026-12-01 10:27:13 UTC  CROP  P28 P28_c01.jpg scan_box=1399,647,1658,739 size=700x249 on=G04
2026-12-01 10:27:13 UTC  CROP  P28 P28_c02.jpg scan_box=1508,662,1642,729 size=700x350 on=G04
2026-12-01 10:27:13 UTC  CROP  P29 P29_c01.jpg scan_box=1398,767,1659,848 size=700x217 on=G04
2026-12-01 10:27:14 UTC  CROP  P29 P29_c02.jpg scan_box=1559,768,1657,841 size=700x521 on=G04
2026-12-01 10:27:14 UTC  CROP  P28 P28_c03.jpg scan_box=791,179,1633,337 size=700x131 on=page.jpg
2026-12-01 10:27:14 UTC  CROP  P12 P12_c02.jpg scan_box=624,966,782,1036 size=700x310 on=G05
2026-12-01 10:27:14 UTC  CROP  P12 P12_c03.jpg scan_box=851,966,960,1071 size=700x674 on=G05
2026-12-01 10:27:14 UTC  CROP  P08 P08_c02.jpg scan_box=1072,516,1182,555 size=700x248 on=G03
2026-12-01 10:27:45 UTC  READINGS  places=29 letters=48 seen_sha256=5e2d5615224ec5cb38aa875cc3de65390b7d45a75435e1d9a3f8680abaa4e67e
2026-12-01 10:28:10 UTC  CROP  P28 P28_c04.jpg scan_box=807,176,1241,232 size=700x90 on=G01
2026-12-01 10:28:10 UTC  CROP  P28 P28_c05.jpg scan_box=1243,172,1587,228 size=700x114 on=G01
2026-12-01 10:28:10 UTC  CROP  P28 P28_c06.jpg scan_box=861,257,1324,319 size=700x94 on=G02
2026-12-01 10:28:10 UTC  CROP  P28 P28_c07.jpg scan_box=1306,251,1648,307 size=700x115 on=G02
2026-12-01 10:28:10 UTC  CROP  P15 P15_c07.jpg scan_box=803,1319,953,1415 size=700x448 on=page.jpg
2026-12-01 10:28:10 UTC  CROP  P11 P11_c03.jpg scan_box=826,881,912,927 size=700x374 on=G04
2026-12-01 10:28:11 UTC  CROP  P08 P08_c03.jpg scan_box=989,521,1175,554 size=700x124 on=G03
2026-12-01 10:28:11 UTC  CROP  P02 P02_c03.jpg scan_box=873,137,954,180 size=700x372 on=G01
2026-12-01 10:29:20 UTC  APPLY  places=29 changed=7 page_sha256=a8108db81bd98c3c459131ea17ce86dfc8df5246788ed8a465ff5dcb787bd14d answers_sha256=bfd6aad57f283791f331ad35fdaee1638525162b7ac691c003ab884c0dc88027 unknown_commands=0
2026-12-01 10:29:29 UTC  DONE  all conditions hold
2026-12-01 10:52:39 UTC  DONE  all conditions hold
```
