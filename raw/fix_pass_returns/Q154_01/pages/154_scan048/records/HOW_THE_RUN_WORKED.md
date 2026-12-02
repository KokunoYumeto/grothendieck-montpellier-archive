# How the run worked: Q154_01_154_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_01_154_048

Page: cote 154, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 08:54:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 23 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 29 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:26 UTC  PLACES  places=35 pictures=5 his=0 placed_by_map=43
2026-12-02 08:37:41 UTC  CROP  P01 P01_c01.jpg scan_box=112,18,302,84 size=700x243
2026-12-02 08:37:42 UTC  CROP  P02 P02_c01.jpg scan_box=681,70,1069,167 size=700x175
2026-12-02 08:37:42 UTC  CROP  P04 P04_c01.jpg scan_box=159,323,1061,388 size=700x50
2026-12-02 08:37:42 UTC  CROP  P06 P06_c01.jpg scan_box=407,447,1033,666 size=700x245
2026-12-02 08:37:42 UTC  CROP  P07 P07_c01.jpg scan_box=416,776,586,860 size=700x346 on=G03
2026-12-02 08:37:42 UTC  CROP  P08 P08_c01.jpg scan_box=840,769,986,860 size=700x436 on=G03
2026-12-02 08:37:43 UTC  CROP  P09 P09_c01.jpg scan_box=992,769,1173,860 size=700x352 on=G03
2026-12-02 08:37:43 UTC  CROP  P10 P10_c01.jpg scan_box=600,849,701,927 size=700x541 on=G03
2026-12-02 08:37:43 UTC  CROP  P11 P11_c01.jpg scan_box=708,864,891,926 size=700x237 on=G03
2026-12-02 08:37:43 UTC  CROP  P12 P12_c01.jpg scan_box=197,930,392,1014 size=700x302 on=G03
2026-12-02 08:37:44 UTC  CROP  P13 P13_c01.jpg scan_box=1275,917,1399,1000 size=700x469 on=G03
2026-12-02 08:37:44 UTC  CROP  P15 P15_c01.jpg scan_box=1009,1070,1128,1161 size=700x535 on=G03
2026-12-02 08:37:44 UTC  CROP  P16 P16_c01.jpg scan_box=912,1323,1162,1426 size=700x288 on=G04
2026-12-02 08:37:44 UTC  CROP  P18 P18_c01.jpg scan_box=467,1430,857,1518 size=700x158 on=G04
2026-12-02 08:37:45 UTC  CROP  P19 P19_c01.jpg scan_box=314,1587,1434,1713 size=700x79 on=G04
2026-12-02 08:37:45 UTC  CROP  P20 P20_c01.jpg scan_box=306,1732,482,1833 size=700x402 on=G05
2026-12-02 08:37:45 UTC  CROP  P21 P21_c01.jpg scan_box=765,1726,1235,1827 size=700x150 on=G05
2026-12-02 08:37:45 UTC  CROP  P23 P23_c01.jpg scan_box=475,1877,725,1988 size=700x311 on=G05
2026-12-02 08:37:45 UTC  CROP  P25 P25_c01.jpg scan_box=913,1982,1063,2070 size=700x411 on=G05
2026-12-02 08:37:46 UTC  CROP  P26 P26_c01.jpg scan_box=1233,1988,1392,2074 size=700x379 on=G05
2026-12-02 08:37:46 UTC  CROP  P27 P27_c01.jpg scan_box=1974,82,2361,180 size=700x177 on=G01
2026-12-02 08:37:46 UTC  CROP  P27 P27_c02.jpg scan_box=1979,212,2358,338 size=700x233 on=G01
2026-12-02 08:37:46 UTC  CROP  P29 P29_c01.jpg scan_box=2042,1079,2309,1177 size=700x257 on=G03
2026-12-02 08:37:47 UTC  CROP  P30 P30_c01.jpg scan_box=2403,1077,2881,1173 size=700x141 on=G03
2026-12-02 08:37:47 UTC  CROP  P32 P32_c01.jpg scan_box=2318,1211,2877,1336 size=700x157 on=G04
2026-12-02 08:37:47 UTC  CROP  P33 P33_c01.jpg scan_box=1610,1411,2529,1500 size=700x68 on=G04
2026-12-02 08:37:47 UTC  CROP  P34 P34_c01.jpg scan_box=2531,1503,2910,1627 size=700x229 on=G04
2026-12-02 08:37:47 UTC  CROP  P35 P35_c01.jpg scan_box=2420,1619,2889,1687 size=700x101 on=G05
2026-12-02 08:37:48 UTC  CROP  P37 P37_c01.jpg scan_box=1680,1831,1916,1907 size=700x225 on=G05
2026-12-02 08:37:48 UTC  CROP  P38 P38_c01.jpg scan_box=2126,1883,2597,1982 size=700x147 on=G05
2026-12-02 08:37:48 UTC  CROP  P40 P40_c01.jpg scan_box=2539,1980,2910,2064 size=700x158 on=G05
2026-12-02 08:37:48 UTC  CROP  P42 P42_c01.jpg scan_box=1943,2062,2281,2157 size=700x197 on=G05
2026-12-02 08:37:48 UTC  CROP  P44 P44_c01.jpg scan_box=1212,410,1987,729 size=700x288 on=G02
2026-12-02 08:37:49 UTC  CROP  P46 P46_c01.jpg scan_box=1522,1685,1676,1889 size=528x700 on=G05
2026-12-02 08:38:17 UTC  CROP  P27 P27_c03.jpg scan_box=1998,469,2373,572 size=700x192 on=G01
2026-12-02 08:38:17 UTC  CROP  P46 P46_c02.jpg scan_box=1501,1505,1778,1944 size=442x700 on=G04
2026-12-02 08:38:17 UTC  CROP  P18 P18_c02.jpg scan_box=197,1430,507,1520 size=700x203 on=G04
2026-12-02 08:39:10 UTC  READINGS  places=35 letters=67 seen_sha256=c922b424bbba9fd0b1c3c7753163c8f37ace884e709f4e13683d29d4394fe776
2026-12-02 08:39:47 UTC  CROP  P05 P05_c01.jpg scan_box=423,373,852,475 size=700x166 on=G01
2026-12-02 08:39:47 UTC  CROP  X01 X01_c01.jpg scan_box=306,1358,523,1434 size=700x245 on=G04
2026-12-02 08:39:47 UTC  CROP  X02 X02_c01.jpg scan_box=1852,1079,2116,1164 size=700x225 on=G03
2026-12-02 08:39:48 UTC  CROP  X03 X03_c01.jpg scan_box=431,1873,735,1991 size=700x272 on=G05
2026-12-02 08:39:48 UTC  CROP  X04 X04_c01.jpg scan_box=2247,1757,2629,1840 size=700x152 on=G05
2026-12-02 08:41:42 UTC  APPLY  places=35 changed=29 page_sha256=9f1b67d91dca2964dd84e5fb956ebf55545b86c5f089ec1f87d86405eb66b842 answers_sha256=01cb9940d43795f5379da0cd42a01181379d3eb316e1e0f7206178bb74346efa unknown_commands=0
2026-12-02 08:41:42 UTC  DONE  all conditions hold
2026-12-02 08:54:47 UTC  DONE  all conditions hold
```
