# How the run worked: Q134x2_12_134-2_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_12_134-2_040

Page: cote 134-2, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 2 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: P36 (none (G06 x1.00)), X04 (none (G07 x1.00)).

## The log

```
2026-12-02 08:16:16 UTC  PLACES  places=29 pictures=9 his=0 placed_by_map=52
2026-12-02 08:17:47 UTC  CROP  P01 P01_c01.jpg scan_box=454,161,635,227 size=700x255
2026-12-02 08:17:47 UTC  CROP  P05 P05_c01.jpg scan_box=277,402,356,452 size=700x443
2026-12-02 08:17:48 UTC  CROP  P07 P07_c01.jpg scan_box=532,402,689,451 size=700x218
2026-12-02 08:17:48 UTC  CROP  P08 P08_c01.jpg scan_box=804,409,860,469 size=653x700
2026-12-02 08:17:48 UTC  CROP  P11 P11_c01.jpg scan_box=1454,519,1511,566 size=700x577
2026-12-02 08:17:48 UTC  CROP  P12 P12_c01.jpg scan_box=1454,571,1629,618 size=700x188
2026-12-02 08:17:48 UTC  CROP  P13 P13_c01.jpg scan_box=590,620,669,676 size=700x496
2026-12-02 08:17:49 UTC  CROP  P15 P15_c01.jpg scan_box=1047,631,1635,674 size=700x51
2026-12-02 08:17:49 UTC  CROP  P16 P16_c01.jpg scan_box=723,785,843,832 size=700x274
2026-12-02 08:17:49 UTC  CROP  P18 P18_c01.jpg scan_box=595,833,917,888 size=700x120
2026-12-02 08:17:49 UTC  CROP  P21 P21_c01.jpg scan_box=603,895,647,934 size=700x620
2026-12-02 08:17:49 UTC  CROP  P22 P22_c01.jpg scan_box=1032,874,1142,953 size=700x503
2026-12-02 08:17:50 UTC  CROP  P24 P24_c01.jpg scan_box=178,953,464,1004 size=700x125
2026-12-02 08:17:50 UTC  CROP  P26 P26_c01.jpg scan_box=1384,1054,1501,1100 size=700x275
2026-12-02 08:17:50 UTC  CROP  P29 P29_c01.jpg scan_box=603,1200,758,1255 size=700x248
2026-12-02 08:17:50 UTC  CROP  P30 P30_c01.jpg scan_box=1336,1211,1576,1258 size=700x137
2026-12-02 08:17:50 UTC  CROP  P34 P34_c01.jpg scan_box=391,1546,580,1592 size=700x170
2026-12-02 08:17:50 UTC  CROP  P40 P40_c01.jpg scan_box=399,1652,566,1706 size=700x226
2026-12-02 08:17:51 UTC  CROP  P41 P41_c01.jpg scan_box=177,1710,270,1755 size=700x339
2026-12-02 08:17:51 UTC  CROP  P43 P43_c01.jpg scan_box=715,1756,882,1813 size=700x239
2026-12-02 08:17:51 UTC  CROP  P49 P49_c01.jpg scan_box=668,1917,729,1963 size=700x528
2026-12-02 08:17:51 UTC  CROP  P50 P50_c01.jpg scan_box=1528,1975,1620,2023 size=700x365
2026-12-02 08:17:51 UTC  CROP  P51 P51_c01.jpg scan_box=240,2204,331,2265 size=700x469
2026-12-02 08:17:52 UTC  CROP  P52 P52_c01.jpg scan_box=554,2201,842,2284 size=700x202
2026-12-02 08:17:52 UTC  CROP  P55 P55_c01.jpg scan_box=47,2244,156,2340 size=700x617 on=page.jpg
2026-12-02 08:17:52 UTC  CROP  P55 P55_c02.jpg scan_box=786,15,898,88 size=700x456 on=page.jpg
2026-12-02 08:18:52 UTC  READINGS  places=29 letters=55 seen_sha256=abba448f98cf8ae203b93fff8fca489fbaa88907214a510e1b8f82ff5a0d7174
2026-12-02 08:20:08 UTC  CROP  P55 P55_c03.jpg scan_box=40,229,155,313 size=700x511 on=G01
2026-12-02 08:20:08 UTC  CROP  P48 P48_c01.jpg scan_box=1299,1854,1436,1918 size=700x327
2026-12-02 08:20:08 UTC  CROP  X01 X01_c01.jpg scan_box=1425,250,1577,320 size=700x322 on=G01
2026-12-02 08:20:08 UTC  CROP  X02 X02_c01.jpg scan_box=1406,410,1592,477 size=700x252 on=G02
2026-12-02 08:20:08 UTC  CROP  P30 P30_c02.jpg scan_box=1468,1210,1605,1259 size=700x250
2026-12-02 08:22:18 UTC  APPLY  places=29 changed=15 page_sha256=650744729b50932995002414706b9148b7abdac88cfffb2cedab0fe9d97c7a36 answers_sha256=b456a7ac00de503c2f62915fbe36c7890a7f7a9862b3dc5eed9549b06f6ada53 unknown_commands=0
2026-12-02 08:22:18 UTC  DONE  all conditions hold
2026-12-02 08:50:30 UTC  APPLY  places=29 changed=17 page_sha256=527682e4371b21dbf3ae5a405225ef62b49c729b3dd7ef9b8fbb34db3604ef52 answers_sha256=18c29d1a102464b7b092302c70a7e236983d50c429a3764f0f961807c8c105e4 unknown_commands=0
2026-12-02 08:50:30 UTC  DONE  all conditions hold
2026-12-02 08:53:17 UTC  DONE  all conditions hold
```
