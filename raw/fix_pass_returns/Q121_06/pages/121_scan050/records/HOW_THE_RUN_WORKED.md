# How the run worked: Q121_06_121_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_06_121_050

Page: cote 121, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:08 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=39
2026-12-02 09:10:18 UTC  CROP  P01 P01_c01.jpg scan_box=859,56,940,140 size=675x700
2026-12-02 09:10:18 UTC  CROP  P03 P03_c01.jpg scan_box=847,118,1126,195 size=700x193
2026-12-02 09:10:18 UTC  CROP  P04 P04_c01.jpg scan_box=211,139,844,256 size=700x129
2026-12-02 09:10:18 UTC  CROP  P05 P05_c01.jpg scan_box=222,343,700,431 size=700x129
2026-12-02 09:10:18 UTC  CROP  P06 P06_c01.jpg scan_box=254,418,416,520 size=700x441
2026-12-02 09:10:19 UTC  CROP  P07 P07_c01.jpg scan_box=564,426,704,495 size=700x345
2026-12-02 09:10:19 UTC  CROP  P08 P08_c01.jpg scan_box=1247,391,1426,489 size=700x383
2026-12-02 09:10:19 UTC  CROP  P09 P09_c01.jpg scan_box=985,484,1400,603 size=700x201
2026-12-02 09:10:19 UTC  CROP  P10 P10_c01.jpg scan_box=232,531,642,613 size=700x140
2026-12-02 09:10:19 UTC  CROP  P11 P11_c01.jpg scan_box=145,604,557,712 size=700x183
2026-12-02 09:10:19 UTC  CROP  P12 P12_c01.jpg scan_box=612,741,693,814 size=700x631
2026-12-02 09:10:20 UTC  CROP  P13 P13_c01.jpg scan_box=794,752,906,816 size=700x400
2026-12-02 09:10:20 UTC  CROP  P14 P14_c01.jpg scan_box=1068,736,1163,813 size=700x567
2026-12-02 09:10:20 UTC  CROP  P15 P15_c01.jpg scan_box=930,834,1026,934 size=672x700
2026-12-02 09:10:20 UTC  CROP  P21 P21_c01.jpg scan_box=273,1400,740,1495 size=700x142
2026-12-02 09:10:20 UTC  CROP  P22 P22_c01.jpg scan_box=253,1544,383,1601 size=700x307
2026-12-02 09:10:20 UTC  CROP  P24 P24_c01.jpg scan_box=1020,1525,1090,1589 size=700x640
2026-12-02 09:10:21 UTC  CROP  P26 P26_c01.jpg scan_box=378,1770,715,1866 size=700x199
2026-12-02 09:10:21 UTC  CROP  P26 P26_c02.jpg scan_box=885,1774,1062,1866 size=700x364
2026-12-02 09:10:21 UTC  CROP  P27 P27_c01.jpg scan_box=304,1872,508,1969 size=700x333
2026-12-02 09:10:21 UTC  CROP  P28 P28_c01.jpg scan_box=545,1876,665,1964 size=700x513
2026-12-02 09:10:21 UTC  CROP  P29 P29_c01.jpg scan_box=661,1892,959,1964 size=700x169
2026-12-02 09:10:22 UTC  CROP  P30 P30_c01.jpg scan_box=1100,1860,1517,2059 size=700x334
2026-12-02 09:10:22 UTC  CROP  P31 P31_c01.jpg scan_box=536,1955,869,2039 size=700x177
2026-12-02 09:10:22 UTC  CROP  P33 P33_c01.jpg scan_box=471,2182,592,2281 size=700x573
2026-12-02 09:10:22 UTC  CROP  P36 P36_c01.jpg scan_box=1221,2119,1433,2243 size=700x409
2026-12-02 09:10:22 UTC  CROP  P37 P37_c01.jpg scan_box=1250,2189,1527,2297 size=700x273
2026-12-02 09:10:23 UTC  CROP  P38 P38_c01.jpg scan_box=377,2279,467,2329 size=700x389
2026-12-02 09:10:23 UTC  CROP  P39 P39_c01.jpg scan_box=1076,2268,1253,2339 size=700x281
2026-12-02 09:10:23 UTC  CROP  P42 P42_c01.jpg scan_box=3,2068,372,2356 size=700x546 on=page.jpg
2026-12-02 09:12:18 UTC  READINGS  places=29 letters=58 seen_sha256=34c0d4b3b6a100455187906393b7d1c6e219c0a1d4848f0e315d7b4a5a3a9884
2026-12-02 09:14:11 UTC  CROP  P30 P30_c02.jpg scan_box=959,1877,1062,1958 size=700x550
2026-12-02 09:14:11 UTC  CROP  P31 P31_c02.jpg scan_box=1231,1874,1510,1969 size=700x238 on=G04
2026-12-02 09:14:11 UTC  CROP  P42 P42_c02.jpg scan_box=53,2177,302,2344 size=700x469 on=G05
2026-12-02 09:21:46 UTC  CROP  P31 P31_c03.jpg scan_box=1383,1875,1465,1954 size=700x674 on=G04
2026-12-02 09:22:41 UTC  CROP  X01 X01_c01.jpg scan_box=96,1719,243,1875 size=660x700 on=G04
2026-12-02 09:22:41 UTC  CROP  X02 X02_c01.jpg scan_box=1168,1750,1652,1875 size=700x181 on=G04
2026-12-02 09:24:07 UTC  APPLY  places=29 changed=13 page_sha256=16aaa07bda0c1c0412f6b06cf1aee65c1b76efd7aef0e80c36d25aafa9c221ec answers_sha256=ff225951118f7ffb97d236731688a2ffa8f70a0a24b5158f94696376ef534031 unknown_commands=0
2026-12-02 09:24:07 UTC  DONE  all conditions hold
2026-12-02 09:39:24 UTC  DONE  all conditions hold
```
