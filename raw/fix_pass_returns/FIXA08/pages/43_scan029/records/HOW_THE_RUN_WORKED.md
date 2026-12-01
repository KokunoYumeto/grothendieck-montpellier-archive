# How the run worked: FIXA08_43_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_029

Page: cote 43, scan 29. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:16:31 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=0
2026-12-01 10:29:45 UTC  CROP  P01 P01_c01.jpg scan_box=522,167,754,256 size=700x269
2026-12-01 10:29:45 UTC  CROP  P02 P02_c01.jpg scan_box=716,435,899,514 size=700x302
2026-12-01 10:29:46 UTC  CROP  P03 P03_c01.jpg scan_box=641,503,858,591 size=700x284
2026-12-01 10:29:46 UTC  CROP  P04 P04_c01.jpg scan_box=1416,497,1510,574 size=700x573
2026-12-01 10:29:47 UTC  CROP  P05 P05_c01.jpg scan_box=1514,525,1595,574 size=700x423
2026-12-01 10:29:47 UTC  CROP  P06 P06_c01.jpg scan_box=1616,500,1707,573 size=700x562
2026-12-01 10:29:48 UTC  CROP  P07 P07_c01.jpg scan_box=465,590,933,678 size=700x132
2026-12-01 10:29:48 UTC  CROP  P07 P07_c02.jpg scan_box=974,562,1585,628 size=700x76
2026-12-01 10:29:49 UTC  CROP  P08 P08_c01.jpg scan_box=675,644,1178,731 size=700x121
2026-12-01 10:29:49 UTC  CROP  P08 P08_c02.jpg scan_box=947,629,1422,707 size=700x115
2026-12-01 10:29:50 UTC  CROP  P08 P08_c03.jpg scan_box=480,701,1096,797 size=700x109
2026-12-01 10:29:50 UTC  CROP  P08 P08_c04.jpg scan_box=1108,692,1645,775 size=700x108
2026-12-01 10:29:51 UTC  CROP  P08 P08_c05.jpg scan_box=1579,595,1742,703 size=700x464 on=page.jpg
2026-12-01 10:29:51 UTC  CROP  P09 P09_c01.jpg scan_box=367,789,460,867 size=700x587
2026-12-01 10:29:52 UTC  CROP  P10 P10_c01.jpg scan_box=472,818,627,869 size=700x230
2026-12-01 10:29:52 UTC  CROP  P11 P11_c01.jpg scan_box=650,796,943,866 size=700x167
2026-12-01 10:49:58 UTC  CROP  P12 P12_c01.jpg scan_box=1112,857,1342,962 size=700x320
2026-12-01 10:49:59 UTC  CROP  P13 P13_c01.jpg scan_box=1405,851,1520,947 size=700x584
2026-12-01 10:49:59 UTC  CROP  P16 P16_c01.jpg scan_box=1448,956,1533,1035 size=700x651
2026-12-01 10:50:00 UTC  CROP  P17 P17_c01.jpg scan_box=1585,960,1680,1036 size=700x560
2026-12-01 10:50:00 UTC  CROP  P19 P19_c01.jpg scan_box=139,865,632,1235 size=700x525 on=page.jpg
2026-12-01 10:50:01 UTC  CROP  P20 P20_c01.jpg scan_box=943,1166,1179,1305 size=700x412
2026-12-01 10:51:18 UTC  CROP  P20 P20_c02.jpg scan_box=1379,1157,1525,1271 size=700x547
2026-12-01 10:51:18 UTC  CROP  P21 P21_c01.jpg scan_box=777,1487,864,1575 size=692x700
2026-12-01 10:51:19 UTC  CROP  P22 P22_c01.jpg scan_box=1281,1454,1435,1575 size=700x550
2026-12-01 10:51:19 UTC  CROP  P23 P23_c01.jpg scan_box=1490,1441,1692,1566 size=700x433
2026-12-01 10:51:20 UTC  CROP  P24 P24_c01.jpg scan_box=588,1820,805,1956 size=700x439
2026-12-01 10:51:20 UTC  CROP  P25 P25_c01.jpg scan_box=715,1905,1106,2044 size=700x249 on=page.jpg
2026-12-01 10:51:28 UTC  CROP  P26 P26_c01.jpg scan_box=574,2017,858,2080 size=700x155
2026-12-01 10:51:28 UTC  CROP  P27 P27_c01.jpg scan_box=694,2062,1220,2146 size=700x112
2026-12-01 10:51:29 UTC  CROP  P27 P27_c02.jpg scan_box=1199,2051,1434,2119 size=700x203
2026-12-01 10:51:29 UTC  CROP  P28 P28_c01.jpg scan_box=1428,2051,1673,2126 size=700x214
2026-12-01 10:51:30 UTC  CROP  P29 P29_c01.jpg scan_box=59,635,406,957 size=700x650 on=page.jpg
2026-12-01 10:51:30 UTC  CROP  P31 P31_c01.jpg scan_box=47,1337,410,1786 size=566x700 on=page.jpg
2026-12-01 10:52:06 UTC  READINGS  places=31 letters=52 seen_sha256=a341483beb1a0cbbf85dfdf5711eaa0768fed47a4c48a01005164950d551ee02
2026-12-01 10:52:40 UTC  CROP  P08 P08_c06.jpg scan_box=1595,598,1738,680 size=700x401
2026-12-01 10:52:40 UTC  CROP  P08 P08_c07.jpg scan_box=939,618,1311,736 size=700x222
2026-12-01 10:52:41 UTC  CROP  P27 P27_c03.jpg scan_box=719,2057,1418,2138 size=700x81
2026-12-01 10:52:41 UTC  CROP  P30 P30_c01.jpg scan_box=39,647,394,961 size=700x619 on=page.jpg
2026-12-01 10:53:34 UTC  APPLY-STOPPED  rows P18 and P30 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 10:53:58 UTC  APPLY  places=31 changed=17 page_sha256=b176176ba767d1b4424f51fc47a5aea1d4bf7ff68fd5c0bab2f660895aca06c8 answers_sha256=d8391dd5c79beee0add65e37a9e3a690818019c9e2cc1ca51656b5c4dd9ab718 unknown_commands=0
2026-12-01 10:54:20 UTC  DONE  all conditions hold
2026-12-01 11:23:21 UTC  DONE  all conditions hold
```
