# How the run worked: Q154_02_154_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_02_154_052

Page: cote 154, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 56 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 58 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

56 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 8 |
| open | 22 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 3 |
| PLAIN | 5 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 33 |
| low | 11 |
| medium | 12 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 35 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:49 UTC  PLACES  places=56 pictures=2 his=0 placed_by_map=67
2026-12-02 08:35:19 UTC  CROP  P01 P01_c01.jpg scan_box=1100,124,1203,210 size=700x584
2026-12-02 08:35:19 UTC  CROP  P03 P03_c01.jpg scan_box=547,218,1214,324 size=700x111
2026-12-02 08:35:19 UTC  CROP  P04 P04_c01.jpg scan_box=1180,182,1687,279 size=700x134
2026-12-02 08:35:20 UTC  CROP  P05 P05_c01.jpg scan_box=732,287,1541,390 size=700x89
2026-12-02 08:35:20 UTC  CROP  P06 P06_c01.jpg scan_box=220,320,583,445 size=700x241
2026-12-02 08:35:20 UTC  CROP  P07 P07_c01.jpg scan_box=702,351,1341,492 size=700x154
2026-12-02 08:35:20 UTC  CROP  P08 P08_c01.jpg scan_box=1247,470,1571,573 size=700x223
2026-12-02 08:35:20 UTC  CROP  P09 P09_c01.jpg scan_box=1510,470,1790,592 size=700x305
2026-12-02 08:35:21 UTC  CROP  P10 P10_c01.jpg scan_box=1120,550,1671,653 size=700x131
2026-12-02 08:35:21 UTC  CROP  P11 P11_c01.jpg scan_box=1457,608,1729,706 size=700x252
2026-12-02 08:35:32 UTC  CROP  P12 P12_c01.jpg scan_box=735,697,888,788 size=700x416
2026-12-02 08:35:33 UTC  CROP  P13 P13_c01.jpg scan_box=895,691,1034,786 size=700x478
2026-12-02 08:35:33 UTC  CROP  P14 P14_c01.jpg scan_box=1355,672,1563,777 size=700x353
2026-12-02 08:35:34 UTC  CROP  P16 P16_c01.jpg scan_box=1084,788,1286,885 size=700x336
2026-12-02 08:35:34 UTC  CROP  P17 P17_c01.jpg scan_box=707,888,899,1002 size=700x416
2026-12-02 08:35:34 UTC  CROP  P18 P18_c01.jpg scan_box=948,910,1101,999 size=700x407
2026-12-02 08:35:34 UTC  CROP  P19 P19_c01.jpg scan_box=1485,865,1701,1002 size=700x444
2026-12-02 08:35:35 UTC  CROP  P21 P21_c01.jpg scan_box=1266,946,1444,1054 size=700x425
2026-12-02 08:36:38 UTC  CROP  P22 P22_c01.jpg scan_box=1421,910,1820,1040 size=700x228
2026-12-02 08:36:38 UTC  CROP  P23 P23_c01.jpg scan_box=605,1114,735,1234 size=700x646
2026-12-02 08:36:38 UTC  CROP  P25 P25_c01.jpg scan_box=178,1344,298,1425 size=700x472
2026-12-02 08:36:39 UTC  CROP  P26 P26_c01.jpg scan_box=447,1300,572,1394 size=700x526
2026-12-02 08:36:39 UTC  CROP  P27 P27_c01.jpg scan_box=331,1372,456,1494 size=700x683
2026-12-02 08:36:39 UTC  CROP  P28 P28_c01.jpg scan_box=212,913,458,1029 size=700x330
2026-12-02 08:36:39 UTC  CROP  P29 P29_c01.jpg scan_box=638,1358,1112,1505 size=700x217
2026-12-02 08:36:39 UTC  CROP  P32 P32_c01.jpg scan_box=976,1435,1366,1538 size=700x185
2026-12-02 08:36:40 UTC  CROP  P34 P34_c01.jpg scan_box=1169,1499,1563,1616 size=700x208
2026-12-02 08:36:40 UTC  CROP  P36 P36_c01.jpg scan_box=831,1681,1170,1761 size=700x165 on=G02
2026-12-02 08:36:40 UTC  CROP  P37 P37_c01.jpg scan_box=1144,1640,1472,1768 size=700x273 on=G02
2026-12-02 08:36:40 UTC  CROP  P38 P38_c01.jpg scan_box=1455,1607,1657,1708 size=700x350 on=G02
2026-12-02 08:36:40 UTC  CROP  P39 P39_c01.jpg scan_box=1475,1658,1845,1749 size=700x172 on=G02
2026-12-02 08:36:40 UTC  CROP  P41 P41_c01.jpg scan_box=1249,1732,1571,1839 size=700x233 on=G02
2026-12-02 08:36:40 UTC  CROP  P45 P45_c01.jpg scan_box=1534,1871,1662,1960 size=700x487 on=G02
2026-12-02 08:36:41 UTC  CROP  P47 P47_c01.jpg scan_box=581,2012,717,2086 size=700x381 on=G02
2026-12-02 08:36:41 UTC  CROP  P48 P48_c01.jpg scan_box=520,2100,605,2181 size=700x667 on=G02
2026-12-02 08:37:46 UTC  CROP  P49 P49_c01.jpg scan_box=2614,22,2930,141 size=700x264
2026-12-02 08:37:46 UTC  CROP  P50 P50_c01.jpg scan_box=1997,121,2623,232 size=700x124
2026-12-02 08:37:47 UTC  CROP  P51 P51_c01.jpg scan_box=2033,188,2335,279 size=700x211
2026-12-02 08:37:47 UTC  CROP  P52 P52_c01.jpg scan_box=2340,163,2518,260 size=700x381
2026-12-02 08:37:47 UTC  CROP  P56 P56_c01.jpg scan_box=2468,367,2828,473 size=700x206
2026-12-02 08:37:47 UTC  CROP  P57 P57_c01.jpg scan_box=2528,453,2648,542 size=700x519
2026-12-02 08:37:48 UTC  CROP  P58 P58_c01.jpg scan_box=2531,445,2670,534 size=700x448
2026-12-02 08:37:48 UTC  CROP  P59 P59_c01.jpg scan_box=2277,531,2631,653 size=700x241
2026-12-02 08:37:48 UTC  CROP  P60 P60_c01.jpg scan_box=2755,589,2936,725 size=700x526
2026-12-02 08:37:48 UTC  CROP  P62 P62_c01.jpg scan_box=2653,708,2969,844 size=700x301
2026-12-02 08:37:48 UTC  CROP  P63 P63_c01.jpg scan_box=2307,860,2634,966 size=700x227
2026-12-02 08:37:48 UTC  CROP  P64 P64_c01.jpg scan_box=2695,827,2825,949 size=700x657 on=G01
2026-12-02 08:37:49 UTC  CROP  P65 P65_c01.jpg scan_box=2274,946,2399,1073 size=689x700 on=G01
2026-12-02 08:37:49 UTC  CROP  P66 P66_c01.jpg scan_box=2027,1040,2285,1154 size=700x309 on=G01
2026-12-02 08:37:49 UTC  CROP  P67 P67_c01.jpg scan_box=2299,1073,2662,1215 size=700x274 on=G01
2026-12-02 08:37:49 UTC  CROP  P69 P69_c01.jpg scan_box=2326,1231,2518,1358 size=700x463 on=G01
2026-12-02 08:37:49 UTC  CROP  P70 P70_c01.jpg scan_box=2274,1460,2690,1563 size=700x173 on=G01
2026-12-02 08:37:50 UTC  CROP  P72 P72_c01.jpg scan_box=176,11,813,141 size=700x143 on=G01
2026-12-02 08:37:50 UTC  CROP  P09 P09_c02.jpg scan_box=740,547,1070,678 size=700x278
2026-12-02 08:37:50 UTC  CROP  P12 P12_c02.jpg scan_box=785,744,904,841 size=700x571
2026-12-02 08:37:50 UTC  CROP  P13 P13_c02.jpg scan_box=926,733,1026,833 size=700x700
2026-12-02 08:37:50 UTC  CROP  P45 P45_c02.jpg scan_box=1461,1875,1573,1956 size=700x506 on=G02
2026-12-02 08:37:51 UTC  CROP  P06 P06_c02.jpg scan_box=220,442,572,548 size=700x211
2026-12-02 08:40:26 UTC  READINGS  places=56 letters=108 seen_sha256=0ae062dfcef2e208e2582b67c347566dd26807b6de35168e7b345b8da01fd837
2026-12-02 08:43:14 UTC  CROP  X01 X01_c01.jpg scan_box=250,226,915,346 size=700x126 on=G01
2026-12-02 08:43:14 UTC  CROP  X02 X02_c01.jpg scan_box=883,1978,1173,2081 size=700x249 on=G02
2026-12-02 08:43:14 UTC  CROP  X03 X03_c01.jpg scan_box=2551,221,2797,310 size=700x253 on=G01
2026-12-02 08:47:31 UTC  APPLY  places=56 changed=21 page_sha256=349cd9c67d500ae5522d3bc49b408258f31dc38338cb7efd3985e921769911c5 answers_sha256=10e4875cfeba17014fcdc46e11a7a0c70497d249e644223481db600645b757be unknown_commands=0
2026-12-02 08:47:31 UTC  DONE  all conditions hold
2026-12-02 09:12:49 UTC  DONE  all conditions hold
```
