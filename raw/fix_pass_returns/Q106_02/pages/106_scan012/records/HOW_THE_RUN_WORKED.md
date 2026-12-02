# How the run worked: Q106_02_106_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_02_106_012

Page: cote 106, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:49 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=32
2026-12-02 11:33:07 UTC  CROP  P02 P02_c01.jpg scan_box=654,390,998,470 size=700x163
2026-12-02 11:33:07 UTC  CROP  P03 P03_c01.jpg scan_box=1423,373,2063,491 size=700x129
2026-12-02 11:33:07 UTC  CROP  P04 P04_c01.jpg scan_box=942,624,1097,705 size=700x366
2026-12-02 11:33:07 UTC  CROP  P05 P05_c01.jpg scan_box=1218,574,1527,679 size=700x238
2026-12-02 11:33:08 UTC  CROP  P06 P06_c01.jpg scan_box=510,710,849,808 size=700x202
2026-12-02 11:33:08 UTC  CROP  P07 P07_c01.jpg scan_box=1949,656,2209,754 size=700x264
2026-12-02 11:33:08 UTC  CROP  P08 P08_c01.jpg scan_box=1438,800,1797,891 size=700x177
2026-12-02 11:33:08 UTC  CROP  P09 P09_c01.jpg scan_box=1241,913,1514,1001 size=700x226
2026-12-02 11:33:08 UTC  CROP  P10 P10_c01.jpg scan_box=1705,863,2114,965 size=700x175
2026-12-02 11:33:08 UTC  CROP  P13 P13_c01.jpg scan_box=1828,1005,1997,1086 size=700x336
2026-12-02 11:33:09 UTC  CROP  P14 P14_c01.jpg scan_box=2027,1007,2168,1086 size=700x392
2026-12-02 11:33:09 UTC  CROP  P15 P15_c01.jpg scan_box=570,1172,976,1321 size=700x257
2026-12-02 11:33:09 UTC  CROP  P16 P16_c01.jpg scan_box=1232,1098,1603,1207 size=700x206
2026-12-02 11:33:09 UTC  CROP  P17 P17_c01.jpg scan_box=1501,1141,1594,1218 size=700x580
2026-12-02 11:33:09 UTC  CROP  P19 P19_c01.jpg scan_box=847,1344,1384,1455 size=700x145
2026-12-02 11:33:09 UTC  CROP  P21 P21_c01.jpg scan_box=743,1837,857,2017 size=443x700
2026-12-02 11:33:10 UTC  CROP  P21 P21_c02.jpg scan_box=910,1824,1333,1941 size=700x194
2026-12-02 11:33:10 UTC  CROP  P22 P22_c01.jpg scan_box=961,1970,1119,2100 size=700x576
2026-12-02 11:33:10 UTC  CROP  P23 P23_c01.jpg scan_box=1011,2107,1153,2213 size=700x523
2026-12-02 11:33:10 UTC  CROP  P26 P26_c01.jpg scan_box=1592,2460,1689,2529 size=700x498 on=G06
2026-12-02 11:33:10 UTC  CROP  P27 P27_c01.jpg scan_box=1032,2536,1552,2655 size=700x160 on=G06
2026-12-02 11:33:10 UTC  CROP  P27 P27_c02.jpg scan_box=257,2568,881,2693 size=700x140 on=G06
2026-12-02 11:33:11 UTC  CROP  P29 P29_c01.jpg scan_box=855,2753,951,2806 size=700x386
2026-12-02 11:33:11 UTC  CROP  P30 P30_c01.jpg scan_box=928,2744,1073,2818 size=700x357
2026-12-02 11:33:11 UTC  CROP  P31 P31_c01.jpg scan_box=1033,2747,1243,2822 size=700x250
2026-12-02 11:33:11 UTC  CROP  P32 P32_c01.jpg scan_box=1289,2721,1580,2890 size=700x407
2026-12-02 11:33:12 UTC  CROP  P33 P33_c01.jpg scan_box=1805,2690,2008,2857 size=700x576
2026-12-02 11:34:14 UTC  CROP  P22 P22_c02.jpg scan_box=958,1958,1204,2112 size=700x438
2026-12-02 11:34:14 UTC  CROP  P21 P21_c03.jpg scan_box=743,1953,848,2022 size=700x460
2026-12-02 11:34:14 UTC  CROP  P28 P28_c01.jpg scan_box=1118,2632,1317,2704 size=700x253
2026-12-02 11:34:14 UTC  CROP  P09 P09_c02.jpg scan_box=1151,892,1509,997 size=700x205
2026-12-02 11:34:14 UTC  CROP  P27 P27_c03.jpg scan_box=1522,2504,2133,2615 size=700x127 on=G06
2026-12-02 11:35:09 UTC  READINGS  places=28 letters=56 seen_sha256=6d5b212f155de518643bd5d8a40425f485a45e9ec7490a203c6e7bb153e001e8
2026-12-02 11:37:46 UTC  APPLY  places=28 changed=15 page_sha256=e55e722faf925a175947814facfd354d98837c286f8cc64dbfdf68fbf9833636 answers_sha256=f3bbf309be254cb056ff22f9a5258a818b1d40593a1f4c5557ae9b0958ab2ad3 unknown_commands=0
2026-12-02 11:37:47 UTC  DONE  all conditions hold
2026-12-02 12:04:08 UTC  APPLY  places=28 changed=15 page_sha256=8cfff30e5b280f94e8f44b5980f975b084983557d7a8231f7774ac9aff57c8f7 answers_sha256=5d2baa04e9ecb6c3a236f8bcc83063dae6ae9910f079b7c405d7374218fdba97 unknown_commands=0
2026-12-02 12:04:08 UTC  DONE  all conditions hold
2026-12-02 12:08:36 UTC  DONE  all conditions hold
```
