# How the run worked: P83_02_83_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_02_83_016

Page: cote 83, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:14:07 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=15
2026-12-02 08:16:16 UTC  CROP  P01 P01_c01.jpg scan_box=213,63,317,153 size=700x606
2026-12-02 08:16:16 UTC  CROP  P02 P02_c01.jpg scan_box=697,120,957,215 size=700x256
2026-12-02 08:16:17 UTC  CROP  P02 P02_c02.jpg scan_box=961,97,1197,198 size=700x300
2026-12-02 08:16:17 UTC  CROP  P03 P03_c01.jpg scan_box=245,638,305,715 size=545x700 on=G02
2026-12-02 08:16:17 UTC  CROP  P04 P04_c01.jpg scan_box=387,634,466,714 size=691x700 on=G02
2026-12-02 08:16:17 UTC  CROP  P07 P07_c01.jpg scan_box=1015,514,1222,661 size=700x497
2026-12-02 08:16:17 UTC  CROP  P07 P07_c02.jpg scan_box=1320,514,1434,588 size=700x454
2026-12-02 08:16:17 UTC  CROP  P08 P08_c01.jpg scan_box=525,893,786,1015 size=700x327
2026-12-02 08:16:18 UTC  CROP  P08 P08_c02.jpg scan_box=316,908,442,1161 size=349x700
2026-12-02 08:16:18 UTC  CROP  P09 P09_c01.jpg scan_box=1351,1058,1665,1203 size=700x323
2026-12-02 08:16:18 UTC  CROP  P09 P09_c02.jpg scan_box=1044,1134,1243,1207 size=700x257
2026-12-02 08:16:18 UTC  CROP  P10 P10_c01.jpg scan_box=194,1299,302,1390 size=700x590
2026-12-02 08:16:18 UTC  CROP  P10 P10_c02.jpg scan_box=492,1552,669,1685 size=700x526
2026-12-02 08:16:18 UTC  CROP  P11 P11_c01.jpg scan_box=1033,1240,1144,1314 size=700x467
2026-12-02 08:16:18 UTC  CROP  P12 P12_c01.jpg scan_box=1169,1370,1250,1441 size=700x614
2026-12-02 08:16:19 UTC  CROP  P13 P13_c01.jpg scan_box=1097,1505,1288,1585 size=700x293
2026-12-02 08:16:19 UTC  CROP  P14 P14_c01.jpg scan_box=790,1402,883,1494 size=700x692
2026-12-02 08:16:19 UTC  CROP  P15 P15_c01.jpg scan_box=924,1259,1038,1343 size=700x516
2026-12-02 08:16:19 UTC  CROP  P16 P16_c01.jpg scan_box=885,1595,1010,1681 size=700x482
2026-12-02 08:16:19 UTC  CROP  P17 P17_c01.jpg scan_box=1299,1272,1611,1505 size=700x523
2026-12-02 08:16:19 UTC  CROP  P20 P20_c01.jpg scan_box=147,1893,479,2005 size=700x236
2026-12-02 08:16:19 UTC  CROP  P21 P21_c01.jpg scan_box=132,2028,537,2133 size=700x181
2026-12-02 08:16:20 UTC  CROP  P21 P21_c02.jpg scan_box=1129,1704,1640,1835 size=700x179
2026-12-02 08:16:20 UTC  CROP  P22 P22_c01.jpg scan_box=902,1865,977,1924 size=700x551
2026-12-02 08:16:20 UTC  CROP  P23 P23_c01.jpg scan_box=1015,1971,1081,2027 size=700x594
2026-12-02 08:16:20 UTC  CROP  P24 P24_c01.jpg scan_box=974,2071,1047,2141 size=700x671
2026-12-02 08:16:20 UTC  CROP  P25 P25_c01.jpg scan_box=834,2069,915,2140 size=700x614
2026-12-02 08:16:20 UTC  CROP  P26 P26_c01.jpg scan_box=800,1953,874,2015 size=700x586
2026-12-02 08:16:21 UTC  CROP  P27 P27_c01.jpg scan_box=793,1862,864,1949 size=571x700
2026-12-02 08:16:21 UTC  CROP  P28 P28_c01.jpg scan_box=1004,1850,1085,1937 size=652x700
2026-12-02 08:16:21 UTC  CROP  P29 P29_c01.jpg scan_box=1062,2024,1121,2089 size=635x700
2026-12-02 08:16:21 UTC  CROP  P30 P30_c01.jpg scan_box=901,2112,973,2171 size=700x574
2026-12-02 08:16:21 UTC  CROP  P31 P31_c01.jpg scan_box=781,1998,850,2072 size=653x700
2026-12-02 08:16:21 UTC  CROP  P32 P32_c01.jpg scan_box=391,2144,579,2236 size=700x343
2026-12-02 08:16:21 UTC  CROP  P33 P33_c01.jpg scan_box=948,2265,1233,2345 size=700x196
2026-12-02 08:18:24 UTC  READINGS  places=29 letters=58 seen_sha256=eaaa563617659ebb4d3e780014e917521cadf0fa7777ffc6d96092156cb0a831
2026-12-02 08:20:12 UTC  CROP  P17 P17_c02.jpg scan_box=1350,1504,1606,1668 size=700x448 on=G04
2026-12-02 08:23:09 UTC  APPLY  places=29 changed=9 page_sha256=cd1d21b0bb74ae9c384043ce6b683c603bf7b4930c22ada803bc8d2558447789 answers_sha256=d5ea49d77ee22c21b72ce60ae34ed9ea15129ff0a7a4728e59193413813f6501 unknown_commands=0
2026-12-02 08:23:09 UTC  DONE  all conditions hold
```
