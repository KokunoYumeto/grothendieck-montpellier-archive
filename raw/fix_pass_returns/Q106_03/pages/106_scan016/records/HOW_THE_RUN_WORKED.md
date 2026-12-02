# How the run worked: Q106_03_106_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_03_106_016

Page: cote 106, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 08:43:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 4 |
| SKELETON | 9 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 14 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:39 UTC  PLACES  places=35 pictures=4 his=0 placed_by_map=45
2026-12-02 08:09:43 UTC  CROP  P01 P01_c01.jpg scan_box=683,106,1183,248 size=700x199
2026-12-02 08:09:43 UTC  CROP  P01 P01_c02.jpg scan_box=971,281,1351,431 size=700x276
2026-12-02 08:09:43 UTC  CROP  P03 P03_c01.jpg scan_box=1734,269,1895,390 size=700x526
2026-12-02 08:09:43 UTC  CROP  P06 P06_c01.jpg scan_box=2020,340,2205,455 size=700x435
2026-12-02 08:09:44 UTC  CROP  P08 P08_c01.jpg scan_box=597,637,741,728 size=700x442
2026-12-02 08:09:44 UTC  CROP  P09 P09_c01.jpg scan_box=1711,616,1979,697 size=700x212
2026-12-02 08:09:44 UTC  CROP  P12 P12_c01.jpg scan_box=305,733,815,860 size=700x174
2026-12-02 08:09:45 UTC  CROP  P16 P16_c01.jpg scan_box=1142,902,1681,1046 size=700x187
2026-12-02 08:09:45 UTC  CROP  P17 P17_c01.jpg scan_box=1161,1017,1494,1164 size=700x309
2026-12-02 08:09:45 UTC  CROP  P18 P18_c01.jpg scan_box=1301,1148,1381,1227 size=700x691
2026-12-02 08:09:45 UTC  CROP  P19 P19_c01.jpg scan_box=1486,1153,1572,1216 size=700x513
2026-12-02 08:09:45 UTC  CROP  P20 P20_c01.jpg scan_box=1476,1208,1557,1295 size=652x700
2026-12-02 08:09:46 UTC  CROP  P21 P21_c01.jpg scan_box=1638,1216,1721,1303 size=668x700
2026-12-02 08:09:46 UTC  CROP  P22 P22_c01.jpg scan_box=1685,1226,1991,1312 size=700x197
2026-12-02 08:09:46 UTC  CROP  P23 P23_c01.jpg scan_box=385,1277,639,1507 size=700x634 on=G02
2026-12-02 08:09:46 UTC  CROP  P23 P23_c02.jpg scan_box=551,1287,802,1509 size=700x619 on=G02
2026-12-02 08:09:46 UTC  CROP  P24 P24_c01.jpg scan_box=322,1537,726,1632 size=700x165
2026-12-02 08:09:47 UTC  CROP  P27 P27_c01.jpg scan_box=354,1691,846,1819 size=700x182
2026-12-02 08:09:47 UTC  CROP  P31 P31_c01.jpg scan_box=653,2095,789,2185 size=700x463
2026-12-02 08:09:47 UTC  CROP  P32 P32_c01.jpg scan_box=1034,2046,1282,2181 size=700x381
2026-12-02 08:09:47 UTC  CROP  P33 P33_c01.jpg scan_box=1908,2042,2223,2185 size=700x318
2026-12-02 08:09:47 UTC  CROP  P34 P34_c01.jpg scan_box=1173,2127,2199,2252 size=700x85
2026-12-02 08:09:48 UTC  CROP  P36 P36_c01.jpg scan_box=1827,2213,1940,2285 size=700x446
2026-12-02 08:09:48 UTC  CROP  P38 P38_c01.jpg scan_box=760,2354,1121,2521 size=700x324 on=G04
2026-12-02 08:09:48 UTC  CROP  P40 P40_c01.jpg scan_box=936,2506,1095,2605 size=700x436
2026-12-02 08:09:48 UTC  CROP  P41 P41_c01.jpg scan_box=1293,2484,1432,2622 size=700x695
2026-12-02 08:09:48 UTC  CROP  P42 P42_c01.jpg scan_box=1862,2444,2134,2574 size=700x335
2026-12-02 08:09:48 UTC  CROP  P44 P44_c01.jpg scan_box=628,2764,914,2885 size=700x296
2026-12-02 08:09:49 UTC  CROP  P46 P46_c01.jpg scan_box=143,1975,524,2257 size=700x518 on=G04
2026-12-02 08:14:30 UTC  CROP  P11 P11_c01.jpg scan_box=1916,595,2208,700 size=700x252
2026-12-02 08:14:30 UTC  CROP  P14 P14_c01.jpg scan_box=1413,687,1879,817 size=700x195
2026-12-02 08:14:30 UTC  CROP  P23 P23_c03.jpg scan_box=379,1251,456,1304 size=700x482 on=G02
2026-12-02 08:14:30 UTC  CROP  P34 P34_c02.jpg scan_box=1216,2123,1581,2192 size=700x132 on=G04
2026-12-02 08:14:30 UTC  CROP  P46 P46_c02.jpg scan_box=287,1983,390,2089 size=680x700 on=G04
2026-12-02 08:17:58 UTC  READINGS  places=35 letters=67 seen_sha256=0d34391a88c58cb77ba2fa0dbf6704b0dfe8656e64fd1177af55cd640af8ae77
2026-12-02 08:31:13 UTC  CROP  P01 P01_c03.jpg scan_box=810,98,981,196 size=700x401
2026-12-02 08:31:14 UTC  CROP  P30 P30_c01.jpg scan_box=1823,1723,2109,1865 size=700x348
2026-12-02 08:31:14 UTC  CROP  P35 P35_c01.jpg scan_box=1425,2222,1830,2342 size=700x207
2026-12-02 08:31:14 UTC  CROP  P44 P44_c02.jpg scan_box=806,2773,1015,2879 size=700x355
2026-12-02 08:34:04 UTC  CROP  P36 P36_c02.jpg scan_box=1943,2208,2057,2281 size=700x448
2026-12-02 08:40:21 UTC  APPLY  places=35 changed=16 page_sha256=1d67d6419ec3cdf131ac0e971e7ca81bc53086048b1248e818899c0ecf88b20b answers_sha256=7c782f3d4d68ba01be519fa8dbc764073e9edbda7eee45f03e61fb41490d9d37 unknown_commands=0
2026-12-02 08:40:21 UTC  DONE  all conditions hold
2026-12-02 08:43:08 UTC  DONE  all conditions hold
```
