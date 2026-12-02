# How the run worked: Q105_04_105_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_04_105_018

Page: cote 105, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: P10 (none (G02 x0.56)).

## The log

```
2026-12-02 09:15:03 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=34
2026-12-02 09:16:19 UTC  CROP  P01 P01_c01.jpg scan_box=308,122,573,254 size=700x349
2026-12-02 09:16:19 UTC  CROP  P03 P03_c01.jpg scan_box=1376,125,1620,218 size=700x267
2026-12-02 09:16:19 UTC  CROP  P04 P04_c01.jpg scan_box=325,241,736,346 size=700x179
2026-12-02 09:16:19 UTC  CROP  P05 P05_c01.jpg scan_box=1580,216,1996,313 size=700x163
2026-12-02 09:16:20 UTC  CROP  P06 P06_c01.jpg scan_box=539,308,1135,430 size=700x143
2026-12-02 09:16:20 UTC  CROP  P07 P07_c01.jpg scan_box=1106,300,1426,391 size=700x199
2026-12-02 09:16:20 UTC  CROP  P08 P08_c01.jpg scan_box=882,418,1357,510 size=700x136
2026-12-02 09:16:20 UTC  CROP  P11 P11_c01.jpg scan_box=1017,855,1267,969 size=700x319
2026-12-02 09:16:20 UTC  CROP  P12 P12_c01.jpg scan_box=1098,1011,1540,1215 size=700x323
2026-12-02 09:16:21 UTC  CROP  P13 P13_c01.jpg scan_box=275,1194,570,1354 size=700x380
2026-12-02 09:16:21 UTC  CROP  P14 P14_c01.jpg scan_box=657,1190,939,1311 size=700x300
2026-12-02 09:16:21 UTC  CROP  P16 P16_c01.jpg scan_box=1816,1228,2201,1394 size=700x302
2026-12-02 09:16:21 UTC  CROP  P18 P18_c01.jpg scan_box=1660,1385,2206,1502 size=700x150
2026-12-02 09:16:21 UTC  CROP  P22 P22_c01.jpg scan_box=574,1787,1148,1933 size=700x178
2026-12-02 09:16:21 UTC  CROP  P23 P23_c01.jpg scan_box=304,1972,814,2091 size=700x163
2026-12-02 09:16:22 UTC  CROP  P24 P24_c01.jpg scan_box=1166,2043,1319,2164 size=700x554
2026-12-02 09:16:22 UTC  CROP  P25 P25_c01.jpg scan_box=1466,2005,1704,2116 size=700x326
2026-12-02 09:16:22 UTC  CROP  P26 P26_c01.jpg scan_box=1199,2133,1475,2262 size=700x327
2026-12-02 09:16:22 UTC  CROP  P27 P27_c01.jpg scan_box=408,2285,612,2431 size=700x501
2026-12-02 09:16:22 UTC  CROP  P28 P28_c01.jpg scan_box=604,2397,956,2523 size=700x251
2026-12-02 09:16:22 UTC  CROP  P28 P28_c02.jpg scan_box=1435,2387,2016,2593 size=700x248
2026-12-02 09:16:23 UTC  CROP  P30 P30_c01.jpg scan_box=370,2730,635,2839 size=700x288
2026-12-02 09:16:23 UTC  CROP  P31 P31_c01.jpg scan_box=1776,2647,1954,2758 size=700x437
2026-12-02 09:16:23 UTC  CROP  P32 P32_c01.jpg scan_box=1930,2643,2152,2772 size=700x407
2026-12-02 09:16:23 UTC  CROP  P35 P35_c01.jpg scan_box=29,1526,292,1735 size=700x556 on=G04
2026-12-02 09:16:23 UTC  CROP  P37 P37_c01.jpg scan_box=14,2532,400,2879 size=700x629 on=G04
2026-12-02 09:16:23 UTC  CROP  X01 X01_c01.jpg scan_box=14,2268,387,2545 size=700x520 on=G04
2026-12-02 09:18:11 UTC  READINGS  places=28 letters=54 seen_sha256=3b0bbd608fdba5636e125ae3d243df80428317275e6e3f8a81b6f3743136a6e9
2026-12-02 09:20:49 UTC  CROP  P08 P08_c02.jpg scan_box=1757,396,2150,498 size=700x182
2026-12-02 09:20:50 UTC  CROP  P13 P13_c02.jpg scan_box=1137,1149,1239,1215 size=700x453
2026-12-02 09:20:50 UTC  CROP  P16 P16_c02.jpg scan_box=252,1325,639,1587 size=700x474
2026-12-02 09:20:50 UTC  CROP  P38 P38_c01.jpg scan_box=133,1422,277,1571 size=677x700 on=G03
2026-12-02 09:20:50 UTC  CROP  P39 P39_c01.jpg scan_box=186,1632,321,1769 size=690x700 on=G03
2026-12-02 09:21:40 UTC  CROP  X02 X02_c01.jpg scan_box=1661,1385,2116,1488 size=700x158 on=G03
2026-12-02 09:23:38 UTC  APPLY  places=28 changed=17 page_sha256=5a49dee5112d4f7de756bec62958c6ee87122b98940fbc82c278b74fa77fe13e answers_sha256=cbacd88c8b52d9e1f026e0367b868f7fd63c94cc5f709fb822d01902a6b18224 unknown_commands=0
2026-12-02 09:23:38 UTC  DONE  all conditions hold
2026-12-02 09:35:19 UTC  DONE  all conditions hold
```
