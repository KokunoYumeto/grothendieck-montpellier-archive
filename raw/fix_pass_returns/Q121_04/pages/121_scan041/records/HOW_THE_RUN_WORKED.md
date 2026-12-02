# How the run worked: Q121_04_121_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_04_121_041

Page: cote 121, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 13 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 31 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:25 UTC  PLACES  places=39 pictures=5 his=0 placed_by_map=16
2026-12-02 11:52:37 UTC  CROP  P01 P01_c01.jpg scan_box=665,17,1038,106 size=700x167
2026-12-02 11:52:37 UTC  CROP  P03 P03_c01.jpg scan_box=325,376,640,502 size=700x280
2026-12-02 11:52:37 UTC  CROP  P03 P03_c02.jpg scan_box=704,382,963,536 size=700x416
2026-12-02 11:52:37 UTC  CROP  P04 P04_c01.jpg scan_box=1094,377,1397,490 size=700x261
2026-12-02 11:52:38 UTC  CROP  P06 P06_c01.jpg scan_box=179,509,529,764 size=700x510
2026-12-02 11:52:38 UTC  CROP  P07 P07_c01.jpg scan_box=706,536,1119,689 size=700x259
2026-12-02 11:52:38 UTC  CROP  P07 P07_c02.jpg scan_box=1117,562,1374,765 size=700x553
2026-12-02 11:52:38 UTC  CROP  P08 P08_c01.jpg scan_box=192,739,674,921 size=700x264
2026-12-02 11:52:38 UTC  CROP  P08 P08_c02.jpg scan_box=685,734,1303,960 size=700x256
2026-12-02 11:52:38 UTC  CROP  P08 P08_c03.jpg scan_box=1304,742,1708,940 size=700x343
2026-12-02 11:52:39 UTC  CROP  P09 P09_c01.jpg scan_box=1378,857,1498,932 size=700x438
2026-12-02 11:52:39 UTC  CROP  P10 P10_c01.jpg scan_box=816,939,1339,1082 size=700x191
2026-12-02 11:52:39 UTC  CROP  P10 P10_c02.jpg scan_box=1314,939,1712,1147 size=700x366
2026-12-02 11:52:39 UTC  CROP  P11 P11_c01.jpg scan_box=173,995,253,1108 size=496x700
2026-12-02 11:52:39 UTC  CROP  P12 P12_c01.jpg scan_box=180,978,726,1353 size=700x481 on=G02
2026-12-02 11:52:39 UTC  CROP  P14 P14_c01.jpg scan_box=470,1487,951,1590 size=700x150
2026-12-02 11:52:40 UTC  CROP  P15 P15_c01.jpg scan_box=555,1596,744,1696 size=700x370 on=G03
2026-12-02 11:52:40 UTC  CROP  P15 P15_c02.jpg scan_box=743,1594,1003,1695 size=700x272 on=G03
2026-12-02 11:52:40 UTC  CROP  P16 P16_c01.jpg scan_box=519,1720,821,1815 size=700x220
2026-12-02 11:52:40 UTC  CROP  P17 P17_c01.jpg scan_box=233,1787,799,2053 size=700x329
2026-12-02 11:52:40 UTC  CROP  P17 P17_c02.jpg scan_box=346,1884,579,2048 size=700x493
2026-12-02 11:54:19 UTC  CROP  P18 P18_c01.jpg scan_box=806,1794,886,1849 size=700x481
2026-12-02 11:54:20 UTC  CROP  P19 P19_c01.jpg scan_box=799,1842,871,1889 size=700x457
2026-12-02 11:54:20 UTC  CROP  P20 P20_c01.jpg scan_box=917,1771,996,1829 size=700x514
2026-12-02 11:54:20 UTC  CROP  P21 P21_c01.jpg scan_box=989,1826,1058,1879 size=700x538
2026-12-02 11:54:20 UTC  CROP  P22 P22_c01.jpg scan_box=945,1853,1022,1899 size=700x418
2026-12-02 11:54:20 UTC  CROP  P23 P23_c01.jpg scan_box=793,1904,852,1957 size=700x629
2026-12-02 11:54:21 UTC  CROP  P24 P24_c01.jpg scan_box=918,1886,996,1933 size=700x422
2026-12-02 11:54:21 UTC  CROP  P25 P25_c01.jpg scan_box=929,1928,1009,1989 size=700x534
2026-12-02 11:54:21 UTC  CROP  P26 P26_c01.jpg scan_box=1257,1867,1350,1933 size=700x497
2026-12-02 11:54:21 UTC  CROP  P27 P27_c01.jpg scan_box=1361,1832,1427,1892 size=700x636
2026-12-02 11:54:21 UTC  CROP  P28 P28_c01.jpg scan_box=1418,1832,1487,1889 size=700x578
2026-12-02 11:54:22 UTC  CROP  P29 P29_c01.jpg scan_box=1376,1873,1492,1936 size=700x380
2026-12-02 11:54:22 UTC  CROP  P30 P30_c01.jpg scan_box=1406,1953,1493,2010 size=700x459
2026-12-02 11:54:22 UTC  CROP  P31 P31_c01.jpg scan_box=1406,1992,1493,2049 size=700x459
2026-12-02 11:54:22 UTC  CROP  P32 P32_c01.jpg scan_box=1482,1959,1538,2024 size=603x700
2026-12-02 11:54:22 UTC  CROP  P33 P33_c01.jpg scan_box=1533,1950,1580,2024 size=445x700
2026-12-02 11:54:22 UTC  CROP  P34 P34_c01.jpg scan_box=1115,1997,1182,2062 size=700x679
2026-12-02 11:54:23 UTC  CROP  P35 P35_c01.jpg scan_box=1138,2088,1201,2139 size=700x567
2026-12-02 11:54:23 UTC  CROP  P36 P36_c01.jpg scan_box=1141,2139,1203,2192 size=700x598
2026-12-02 11:54:23 UTC  CROP  P37 P37_c01.jpg scan_box=624,2058,719,2132 size=700x545 on=G04
2026-12-02 11:54:23 UTC  CROP  P38 P38_c01.jpg scan_box=476,2198,531,2247 size=700x624
2026-12-02 11:54:23 UTC  CROP  P39 P39_c01.jpg scan_box=540,2178,597,2233 size=700x675
2026-12-02 11:54:35 UTC  CROP  P40 P40_c01.jpg scan_box=607,2210,656,2266 size=612x700
2026-12-02 11:54:35 UTC  CROP  P41 P41_c01.jpg scan_box=634,2246,733,2297 size=700x361
2026-12-02 11:54:35 UTC  CROP  P42 P42_c01.jpg scan_box=630,2283,734,2330 size=700x316
2026-12-02 11:56:23 UTC  READINGS  places=39 letters=78 seen_sha256=dadec973d6b7b0947928b67440538f6e3af2fde472196e60f5875d2eae6ca77d
2026-12-02 11:57:34 UTC  CROP  P37 P37_c02.jpg scan_box=154,2074,332,2205 size=700x515 on=G04
2026-12-02 11:57:34 UTC  CROP  P14 P14_c02.jpg scan_box=1165,1486,1287,1581 size=700x545 on=G03
2026-12-02 11:57:35 UTC  CROP  P28 P28_c02.jpg scan_box=1415,1838,1476,1906 size=628x700
2026-12-02 11:57:35 UTC  CROP  P08 P08_c04.jpg scan_box=1211,902,1302,965 size=700x485
2026-12-02 12:02:33 UTC  APPLY  places=39 changed=16 page_sha256=9489d0bef687b9ab7b44f788f95110918d1b4be66e23ba5a4ac02bc1a95fda81 answers_sha256=99e288bfc01c8c02b49b8a3dbc07db15d7dd39afd4783918c132aa1e7872862f unknown_commands=0
2026-12-02 12:02:34 UTC  DONE  all conditions hold
2026-12-02 12:05:30 UTC  DONE  all conditions hold
```
