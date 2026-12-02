# How the run worked: Q1_49_1_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_49_1_072

Page: cote 1, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:24 UTC  PLACES  places=31 pictures=7 his=8 placed_by_map=32
2026-12-02 08:39:14 UTC  CROP  P01 P01_c01.jpg scan_box=483,32,614,189 size=584x700
2026-12-02 08:39:15 UTC  CROP  P02 P02_c01.jpg scan_box=1427,213,1662,346 size=700x396
2026-12-02 08:39:15 UTC  CROP  P02 P02_c02.jpg scan_box=791,216,912,367 size=561x700
2026-12-02 08:39:15 UTC  CROP  P03 P03_c01.jpg scan_box=853,354,963,414 size=700x382
2026-12-02 08:39:15 UTC  CROP  P04 P04_c01.jpg scan_box=531,388,630,447 size=700x417
2026-12-02 08:39:15 UTC  CROP  P05 P05_c01.jpg scan_box=1446,559,1719,693 size=700x344
2026-12-02 08:39:15 UTC  CROP  P05 P05_c02.jpg scan_box=960,429,1144,572 size=700x544
2026-12-02 08:39:15 UTC  CROP  P08 P08_c01.jpg scan_box=1038,718,1142,799 size=700x545
2026-12-02 08:39:16 UTC  CROP  P09 P09_c01.jpg scan_box=626,813,1070,897 size=700x132
2026-12-02 08:39:16 UTC  CROP  P10 P10_c01.jpg scan_box=1093,894,1432,990 size=700x198
2026-12-02 08:39:16 UTC  CROP  P11 P11_c01.jpg scan_box=457,1028,524,1098 size=670x700
2026-12-02 08:39:16 UTC  CROP  P12 P12_c01.jpg scan_box=878,1187,977,1251 size=700x453
2026-12-02 08:39:16 UTC  CROP  P13 P13_c01.jpg scan_box=911,1253,1044,1360 size=700x563
2026-12-02 08:39:16 UTC  CROP  P14 P14_c01.jpg scan_box=1156,1377,1511,1455 size=700x154
2026-12-02 08:39:17 UTC  CROP  P14 P14_c02.jpg scan_box=909,1427,1235,1498 size=700x152
2026-12-02 08:39:17 UTC  CROP  P15 P15_c01.jpg scan_box=756,1480,1118,1564 size=700x162
2026-12-02 08:39:17 UTC  CROP  P15 P15_c02.jpg scan_box=305,1651,480,1740 size=700x356
2026-12-02 08:39:17 UTC  CROP  P15 P15_c03.jpg scan_box=1213,1620,1518,1730 size=700x252
2026-12-02 08:39:17 UTC  CROP  P16 P16_c01.jpg scan_box=453,1751,644,1821 size=700x257
2026-12-02 08:39:17 UTC  CROP  P18 P18_c01.jpg scan_box=1062,1795,1199,1882 size=700x445
2026-12-02 08:39:18 UTC  CROP  P19 P19_c01.jpg scan_box=1204,1813,1496,1891 size=700x187
2026-12-02 08:39:18 UTC  CROP  P20 P20_c01.jpg scan_box=693,1877,889,1987 size=700x393
2026-12-02 08:39:18 UTC  CROP  P20 P20_c02.jpg scan_box=1356,1883,1516,1981 size=700x429
2026-12-02 08:39:18 UTC  CROP  P21 P21_c01.jpg scan_box=1083,2059,1204,2141 size=700x474
2026-12-02 08:39:18 UTC  CROP  P22 P22_c01.jpg scan_box=1179,2047,1469,2154 size=700x258
2026-12-02 08:39:18 UTC  CROP  P23 P23_c01.jpg scan_box=1618,2075,1765,2165 size=700x429 on=page.jpg
2026-12-02 08:39:19 UTC  CROP  P24 P24_c01.jpg scan_box=801,2123,1128,2237 size=700x244
2026-12-02 08:39:19 UTC  CROP  P25 P25_c01.jpg scan_box=724,2244,859,2343 size=700x513
2026-12-02 08:39:19 UTC  CROP  P25 P25_c02.jpg scan_box=1200,2226,1566,2317 size=700x174
2026-12-02 08:39:19 UTC  CROP  P26 P26_c01.jpg scan_box=973,2343,1214,2434 size=700x264
2026-12-02 08:39:19 UTC  CROP  P27 P27_c01.jpg scan_box=1233,2307,1558,2416 size=700x235
2026-12-02 08:39:20 UTC  CROP  P28 P28_c01.jpg scan_box=944,2439,1213,2552 size=700x294
2026-12-02 08:39:20 UTC  CROP  P29 P29_c01.jpg scan_box=567,2517,673,2574 size=700x376
2026-12-02 08:39:20 UTC  CROP  P30 P30_c01.jpg scan_box=868,2514,978,2572 size=700x369
2026-12-02 08:39:20 UTC  CROP  P31 P31_c01.jpg scan_box=1347,2512,1470,2579 size=700x381
2026-12-02 08:39:20 UTC  CROP  P32 P32_c01.jpg scan_box=705,2541,852,2601 size=700x286
2026-12-02 08:39:20 UTC  CROP  P33 P33_c01.jpg scan_box=21,2259,391,2513 size=700x481 on=page.jpg
2026-12-02 08:43:26 UTC  CROP  P02 P02_c03.jpg scan_box=1045,348,1621,448 size=700x122
2026-12-02 08:43:26 UTC  CROP  P15 P15_c04.jpg scan_box=793,1646,955,1739 size=700x402
2026-12-02 08:43:26 UTC  CROP  P33 P33_c02.jpg scan_box=197,2268,386,2385 size=700x433 on=page.jpg
2026-12-02 08:45:15 UTC  READINGS  places=31 letters=62 seen_sha256=ef02b920f4adaf1230c970253378108b5599d045a3c0e49c2b5571fcc22c807e
2026-12-02 08:55:25 UTC  CROP  P20 P20_c03.jpg scan_box=1301,1888,1661,1982 size=700x183
2026-12-02 09:00:08 UTC  APPLY  places=31 changed=12 page_sha256=1bdc0998abd866c6e15adb0e62e5e8469b08a5393160aa414fee9bf67a0c3efe answers_sha256=4ebb9bcb28ecf4c27195a0d17cf3977b377e0ec69193ac38309b17610f839276 unknown_commands=0
2026-12-02 09:00:08 UTC  DONE  all conditions hold
2026-12-02 09:02:21 UTC  DONE  all conditions hold
```
