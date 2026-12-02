# How the run worked: Q83_06_83_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_06_83_205

Page: cote 83, scan 205. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 7 |
| SKELETON | 2 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 28 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 23 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:26 UTC  PLACES  places=34 pictures=4 his=0 placed_by_map=19
2026-12-02 12:25:31 UTC  CROP  P01 P01_c01.jpg scan_box=522,48,1014,235 size=700x266
2026-12-02 12:25:32 UTC  CROP  P02 P02_c01.jpg scan_box=1336,85,1503,171 size=700x360
2026-12-02 12:25:32 UTC  CROP  P03 P03_c01.jpg scan_box=1535,98,1677,176 size=700x385
2026-12-02 12:25:32 UTC  CROP  P04 P04_c01.jpg scan_box=1720,96,1901,178 size=700x317
2026-12-02 12:25:33 UTC  CROP  P05 P05_c01.jpg scan_box=159,263,595,664 size=700x644 on=page.jpg
2026-12-02 12:25:33 UTC  CROP  P10 P10_c01.jpg scan_box=734,236,871,321 size=700x434
2026-12-02 12:25:33 UTC  CROP  P12 P12_c01.jpg scan_box=753,446,1020,525 size=700x207
2026-12-02 12:25:33 UTC  CROP  P13 P13_c01.jpg scan_box=1071,437,1247,510 size=700x290
2026-12-02 12:25:34 UTC  CROP  P14 P14_c01.jpg scan_box=1925,455,2048,520 size=700x370
2026-12-02 12:25:34 UTC  CROP  P15 P15_c01.jpg scan_box=1100,483,1344,600 size=700x336 on=G01
2026-12-02 12:25:34 UTC  CROP  P16 P16_c01.jpg scan_box=688,639,946,748 size=700x296
2026-12-02 12:25:35 UTC  CROP  P17 P17_c01.jpg scan_box=1297,707,1848,818 size=700x141
2026-12-02 12:25:35 UTC  CROP  P21 P21_c01.jpg scan_box=791,988,905,1101 size=700x694
2026-12-02 12:25:35 UTC  CROP  P22 P22_c01.jpg scan_box=902,899,1293,1066 size=700x299
2026-12-02 12:25:35 UTC  CROP  P23 P23_c01.jpg scan_box=1496,962,1967,1056 size=700x140
2026-12-02 12:25:36 UTC  CROP  P25 P25_c01.jpg scan_box=1636,1147,2200,1251 size=700x129
2026-12-02 12:25:36 UTC  CROP  P25 P25_c02.jpg scan_box=1350,1299,2181,1391 size=700x77
2026-12-02 12:25:36 UTC  CROP  P26 P26_c01.jpg scan_box=15,1075,120,1207 size=557x700 on=page.jpg
2026-12-02 12:25:37 UTC  CROP  P27 P27_c01.jpg scan_box=104,1079,210,1189 size=675x700
2026-12-02 12:25:37 UTC  CROP  P30 P30_c01.jpg scan_box=535,1237,1011,1366 size=700x190
2026-12-02 12:25:37 UTC  CROP  P39 P39_c01.jpg scan_box=361,1469,854,1605 size=700x193
2026-12-02 12:25:37 UTC  CROP  P40 P40_c01.jpg scan_box=933,1464,1023,1524 size=700x467
2026-12-02 12:27:33 UTC  CROP  P08 P08_c01.jpg scan_box=403,571,488,660 size=669x700 on=page.jpg
2026-12-02 12:27:33 UTC  CROP  P17 P17_c02.jpg scan_box=983,716,1120,893 size=542x700
2026-12-02 12:27:33 UTC  CROP  P18 P18_c01.jpg scan_box=527,906,803,1041 size=700x342
2026-12-02 12:27:34 UTC  CROP  P20 P20_c01.jpg scan_box=792,945,914,1079 size=637x700
2026-12-02 12:27:34 UTC  CROP  P23 P23_c02.jpg scan_box=1318,968,1456,1032 size=700x325
2026-12-02 12:27:34 UTC  CROP  P25 P25_c03.jpg scan_box=1382,1303,1604,1383 size=700x252
2026-12-02 12:27:34 UTC  CROP  P29 P29_c01.jpg scan_box=100,1180,274,1247 size=700x270
2026-12-02 12:27:35 UTC  CROP  P30 P30_c02.jpg scan_box=995,1282,1204,1362 size=700x268
2026-12-02 12:27:35 UTC  CROP  P32 P32_c01.jpg scan_box=71,1454,302,1671 size=700x658
2026-12-02 12:27:35 UTC  CROP  P34 P34_c01.jpg scan_box=134,1460,185,1510 size=700x686
2026-12-02 12:27:35 UTC  CROP  P35 P35_c01.jpg scan_box=180,1630,228,1669 size=700x569
2026-12-02 12:27:36 UTC  CROP  P36 P36_c01.jpg scan_box=242,1557,299,1621 size=623x700
2026-12-02 12:27:36 UTC  CROP  P38 P38_c01.jpg scan_box=207,1485,294,1549 size=700x515
2026-12-02 12:29:12 UTC  READINGS  places=34 letters=67 seen_sha256=b0a7935342cdc864f1cc3142031d3a718e339d13bbe0f2a4ce574cdf1796e18b
2026-12-02 12:30:58 UTC  CROP  P25 P25_c04.jpg scan_box=1811,1222,2273,1302 size=700x121
2026-12-02 12:30:58 UTC  CROP  P38 P38_c02.jpg scan_box=103,1493,138,1532 size=628x700
2026-12-02 12:30:58 UTC  CROP  X01 X01_c01.jpg scan_box=403,359,500,476 size=580x700 on=page.jpg
2026-12-02 12:30:58 UTC  CROP  X02 X02_c01.jpg scan_box=1159,1445,1273,1537 size=700x565 on=G04
2026-12-02 12:36:18 UTC  APPLY  places=34 changed=12 page_sha256=81a587473b62b13196925f4d5f13e323b57ca7fe8537c535b9eeb6d353dd6121 answers_sha256=8f3e52afed39a35063ab389b92aa963aa4fb4527f7fb5cfb9c86037943d9c27c unknown_commands=0
2026-12-02 12:36:18 UTC  DONE  all conditions hold
2026-12-02 12:49:11 UTC  DONE  all conditions hold
2026-12-02 12:55:26 UTC  DONE  all conditions hold
```
