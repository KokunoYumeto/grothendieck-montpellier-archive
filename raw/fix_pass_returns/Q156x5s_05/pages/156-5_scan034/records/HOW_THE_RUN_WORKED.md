# How the run worked: Q156x5s_05_156-5_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_05_156-5_034

Page: cote 156-5, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:38:08 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=30
2026-12-02 15:39:39 UTC  CROP  P01 P01_c01.jpg scan_box=473,51,822,126 size=700x150
2026-12-02 15:39:39 UTC  CROP  P01 P01_c02.jpg scan_box=1461,147,1658,267 size=700x426
2026-12-02 15:39:40 UTC  CROP  P03 P03_c01.jpg scan_box=406,507,472,570 size=700x668
2026-12-02 15:39:40 UTC  CROP  P04 P04_c01.jpg scan_box=995,492,1090,565 size=700x538
2026-12-02 15:39:40 UTC  CROP  P05 P05_c01.jpg scan_box=1292,477,1447,544 size=700x303
2026-12-02 15:39:40 UTC  CROP  P06 P06_c01.jpg scan_box=458,587,678,666 size=700x251
2026-12-02 15:39:40 UTC  CROP  P07 P07_c01.jpg scan_box=673,573,807,651 size=700x407
2026-12-02 15:39:40 UTC  CROP  P08 P08_c01.jpg scan_box=1348,543,1573,628 size=700x264
2026-12-02 15:39:40 UTC  CROP  P09 P09_c01.jpg scan_box=455,783,557,859 size=700x522
2026-12-02 15:39:41 UTC  CROP  P10 P10_c01.jpg scan_box=1351,715,1595,797 size=700x235
2026-12-02 15:39:41 UTC  CROP  P12 P12_c01.jpg scan_box=1225,930,1436,1033 size=700x342
2026-12-02 15:39:41 UTC  CROP  P15 P15_c01.jpg scan_box=1108,1088,1188,1201 size=496x700 on=G04
2026-12-02 15:39:41 UTC  CROP  P17 P17_c01.jpg scan_box=1239,1171,1661,1298 size=700x211
2026-12-02 15:39:41 UTC  CROP  P18 P18_c01.jpg scan_box=574,1334,721,1435 size=700x481
2026-12-02 15:39:42 UTC  CROP  P20 P20_c01.jpg scan_box=1249,1318,1396,1403 size=700x405
2026-12-02 15:39:42 UTC  CROP  P22 P22_c01.jpg scan_box=208,1499,615,1604 size=700x181
2026-12-02 15:39:42 UTC  CROP  P23 P23_c01.jpg scan_box=267,1571,694,1666 size=700x156
2026-12-02 15:39:42 UTC  CROP  P24 P24_c01.jpg scan_box=728,1550,891,1671 size=700x520
2026-12-02 15:39:42 UTC  CROP  P25 P25_c01.jpg scan_box=1023,1544,1272,1669 size=700x351
2026-12-02 15:39:43 UTC  CROP  P26 P26_c01.jpg scan_box=1424,1479,1558,1591 size=700x585
2026-12-02 15:39:43 UTC  CROP  P27 P27_c01.jpg scan_box=282,1678,429,1770 size=700x438
2026-12-02 15:39:43 UTC  CROP  P28 P28_c01.jpg scan_box=1445,1880,1634,1949 size=700x256
2026-12-02 15:39:43 UTC  CROP  P29 P29_c01.jpg scan_box=303,2010,833,2089 size=700x104
2026-12-02 15:39:43 UTC  CROP  P30 P30_c01.jpg scan_box=775,2134,857,2249 size=499x700
2026-12-02 15:39:43 UTC  CROP  P31 P31_c01.jpg scan_box=15,350,633,956 size=700x686 on=page.jpg
2026-12-02 15:39:44 UTC  CROP  P31 P31_c02.jpg scan_box=0,852,263,1462 size=302x700 on=page.jpg
2026-12-02 15:41:12 UTC  CROP  P29 P29_c02.jpg scan_box=766,2016,1023,2128 size=700x305
2026-12-02 15:41:13 UTC  CROP  P31 P31_c03.jpg scan_box=0,912,322,1462 size=410x700 on=page.jpg
2026-12-02 15:42:22 UTC  READINGS  places=26 letters=45 seen_sha256=df9b728cc3044d6d999cb366066d29837969c3621cf19d34305f76619c69ef86
2026-12-02 15:44:24 UTC  CROP  X01 X01_c01.jpg scan_box=272,1753,645,1850 size=700x182 on=G04
2026-12-02 15:44:25 UTC  CROP  X02 X02_c01.jpg scan_box=606,749,763,835 size=700x383 on=G02
2026-12-02 15:47:10 UTC  APPLY  places=26 changed=14 page_sha256=19e0b6da2b072ce63f7678ae2abbdd795c08f9f8010de030fc670bb785afb733 answers_sha256=4f35b5cbcfdffbaf1e161e839f50ccba9294e2184c174e997a1b06aa66cd076c unknown_commands=0
2026-12-02 15:47:11 UTC  DONE  all conditions hold
```
