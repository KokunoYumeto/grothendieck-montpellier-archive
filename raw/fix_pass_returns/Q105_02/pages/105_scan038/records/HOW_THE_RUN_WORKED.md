# How the run worked: Q105_02_105_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_02_105_038

Page: cote 105, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:50 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=29
2026-12-02 08:43:10 UTC  CROP  P01 P01_c01.jpg scan_box=171,111,434,221 size=700x293
2026-12-02 08:43:10 UTC  CROP  P02 P02_c01.jpg scan_box=750,119,1057,208 size=700x203
2026-12-02 08:43:10 UTC  CROP  P05 P05_c01.jpg scan_box=1452,250,2039,353 size=700x123
2026-12-02 08:43:10 UTC  CROP  P06 P06_c01.jpg scan_box=377,340,1066,448 size=700x110 on=G01
2026-12-02 08:43:10 UTC  CROP  P07 P07_c01.jpg scan_box=1406,353,1636,543 size=700x578 on=G01
2026-12-02 08:43:10 UTC  CROP  P08 P08_c01.jpg scan_box=569,500,762,581 size=700x294
2026-12-02 08:43:11 UTC  CROP  P09 P09_c01.jpg scan_box=830,579,1151,762 size=700x399
2026-12-02 08:43:11 UTC  CROP  P12 P12_c01.jpg scan_box=279,1046,444,1116 size=700x297
2026-12-02 08:43:11 UTC  CROP  P13 P13_c01.jpg scan_box=1446,1007,1600,1092 size=700x386
2026-12-02 08:43:11 UTC  CROP  P14 P14_c01.jpg scan_box=682,1109,1214,1218 size=700x143
2026-12-02 08:43:11 UTC  CROP  P15 P15_c01.jpg scan_box=1481,1390,1604,1515 size=689x700
2026-12-02 08:43:11 UTC  CROP  P16 P16_c01.jpg scan_box=1723,1378,1913,1504 size=700x464
2026-12-02 08:43:12 UTC  CROP  P17 P17_c01.jpg scan_box=774,1514,997,1622 size=700x339
2026-12-02 08:43:12 UTC  CROP  P17 P17_c02.jpg scan_box=969,1522,1365,1638 size=700x205
2026-12-02 08:43:12 UTC  CROP  P18 P18_c01.jpg scan_box=164,1532,380,1638 size=700x344
2026-12-02 08:43:13 UTC  CROP  P19 P19_c01.jpg scan_box=428,1856,855,1951 size=700x156
2026-12-02 08:43:13 UTC  CROP  P21 P21_c01.jpg scan_box=1290,1922,1794,2026 size=700x144
2026-12-02 08:43:13 UTC  CROP  P22 P22_c01.jpg scan_box=1033,2028,1592,2119 size=700x114
2026-12-02 08:43:13 UTC  CROP  P23 P23_c01.jpg scan_box=1644,2014,2006,2111 size=700x188
2026-12-02 08:43:13 UTC  CROP  P24 P24_c01.jpg scan_box=1383,2115,1972,2274 size=700x189
2026-12-02 08:43:13 UTC  CROP  P25 P25_c01.jpg scan_box=1257,2064,1620,2149 size=700x164
2026-12-02 08:43:14 UTC  CROP  P26 P26_c01.jpg scan_box=152,2101,394,2302 size=700x581
2026-12-02 08:43:14 UTC  CROP  P26 P26_c02.jpg scan_box=553,2087,919,2221 size=700x256
2026-12-02 08:43:14 UTC  CROP  P27 P27_c01.jpg scan_box=814,2319,1415,2630 size=700x362
2026-12-02 08:43:14 UTC  CROP  P29 P29_c01.jpg scan_box=999,2769,1424,2901 size=700x217
2026-12-02 08:43:14 UTC  CROP  P31 P31_c01.jpg scan_box=1421,745,2194,922 size=700x160 on=G02
2026-12-02 08:43:14 UTC  CROP  P33 P33_c01.jpg scan_box=740,1975,993,2123 size=700x409 on=G04
2026-12-02 08:44:43 UTC  CROP  P33 P33_c02.jpg scan_box=726,1921,1033,2121 size=700x456 on=G04
2026-12-02 08:45:34 UTC  READINGS  places=25 letters=48 seen_sha256=5f243e34464ddfb589b33ba68222480374fec0d21bc1825e13cee8eb83bd456c
2026-12-02 08:47:31 UTC  CROP  P14 P14_c02.jpg scan_box=888,1084,1006,1200 size=700x688
2026-12-02 08:47:31 UTC  CROP  P26 P26_c03.jpg scan_box=152,2140,700,2503 size=700x464
2026-12-02 08:47:31 UTC  CROP  P29 P29_c02.jpg scan_box=605,2689,1041,2792 size=700x165
2026-12-02 08:47:32 UTC  CROP  P29 P29_c03.jpg scan_box=1283,2700,1578,2791 size=700x216
2026-12-02 08:47:32 UTC  CROP  P31 P31_c02.jpg scan_box=1365,736,1988,899 size=700x183 on=G02
2026-12-02 08:48:19 UTC  CROP  P26 P26_c04.jpg scan_box=77,2310,255,2576 size=468x700 on=page.jpg
2026-12-02 08:48:19 UTC  CROP  P31 P31_c03.jpg scan_box=1796,745,2057,830 size=700x228 on=G02
2026-12-02 08:49:57 UTC  CROP  X01 X01_c01.jpg scan_box=826,2224,1443,2330 size=700x120 on=G04
2026-12-02 08:51:31 UTC  APPLY  places=25 changed=19 page_sha256=a87684bafe87bd70c58f73196642cd95c12ba6adeb2abd8f688165a42bfa97c4 answers_sha256=0e403dd9d05edc6ba7ef422fe02479dfbb1e0a9a1e9084dd6cd705e5af588706 unknown_commands=0
2026-12-02 08:51:32 UTC  DONE  all conditions hold
2026-12-02 09:13:59 UTC  DONE  all conditions hold
```
