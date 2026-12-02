# How the run worked: Q154_04_154_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_04_154_063

Page: cote 154, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:41 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=35
2026-12-02 09:04:46 UTC  CROP  P01 P01_c01.jpg scan_box=756,25,853,128 size=659x700
2026-12-02 09:04:46 UTC  CROP  P02 P02_c01.jpg scan_box=374,155,827,432 size=700x428
2026-12-02 09:04:46 UTC  CROP  P02 P02_c02.jpg scan_box=839,179,1289,435 size=700x398
2026-12-02 09:04:46 UTC  CROP  P03 P03_c01.jpg scan_box=177,468,446,569 size=700x263 on=G02
2026-12-02 09:04:46 UTC  CROP  P05 P05_c01.jpg scan_box=747,807,1050,893 size=700x199
2026-12-02 09:04:46 UTC  CROP  P07 P07_c01.jpg scan_box=388,1013,969,1146 size=700x160 on=G03
2026-12-02 09:04:47 UTC  CROP  P07 P07_c02.jpg scan_box=451,1138,956,1273 size=700x187 on=G03
2026-12-02 09:04:47 UTC  CROP  P08 P08_c01.jpg scan_box=496,1329,1071,1431 size=700x124 on=G03
2026-12-02 09:04:47 UTC  CROP  P10 P10_c01.jpg scan_box=1191,1576,1621,1675 size=700x161 on=G04
2026-12-02 09:04:47 UTC  CROP  P12 P12_c01.jpg scan_box=748,1807,1106,1945 size=700x270 on=G05
2026-12-02 09:04:47 UTC  CROP  P13 P13_c01.jpg scan_box=892,1837,1541,1964 size=700x137 on=G05
2026-12-02 09:04:48 UTC  CROP  P14 P14_c01.jpg scan_box=391,1911,1198,2027 size=700x101 on=G05
2026-12-02 09:04:48 UTC  CROP  P15 P15_c01.jpg scan_box=173,2051,467,2138 size=700x207 on=G05
2026-12-02 09:04:48 UTC  CROP  P16 P16_c01.jpg scan_box=288,2118,678,2197 size=700x142 on=G05
2026-12-02 09:04:48 UTC  CROP  P17 P17_c01.jpg scan_box=2120,115,2305,189 size=700x280 on=G01
2026-12-02 09:04:48 UTC  CROP  P18 P18_c01.jpg scan_box=2407,118,2817,185 size=700x114 on=G01
2026-12-02 09:04:49 UTC  CROP  P19 P19_c01.jpg scan_box=1855,239,2070,329 size=700x293 on=G01
2026-12-02 09:04:49 UTC  CROP  P19 P19_c02.jpg scan_box=2083,238,2376,332 size=700x225 on=G01
2026-12-02 09:04:49 UTC  CROP  P20 P20_c01.jpg scan_box=1661,355,1827,430 size=700x316 on=G02
2026-12-02 09:04:49 UTC  CROP  P21 P21_c01.jpg scan_box=1833,344,2080,446 size=700x289 on=G02
2026-12-02 09:04:50 UTC  CROP  P22 P22_c01.jpg scan_box=1673,418,2122,548 size=700x203 on=G02
2026-12-02 09:04:50 UTC  CROP  P24 P24_c01.jpg scan_box=1661,533,2038,667 size=700x249 on=G02
2026-12-02 09:04:50 UTC  CROP  P25 P25_c01.jpg scan_box=1640,662,1979,771 size=700x225 on=G02
2026-12-02 09:04:50 UTC  CROP  P26 P26_c01.jpg scan_box=2579,657,2959,754 size=700x179 on=G02
2026-12-02 09:04:50 UTC  CROP  P27 P27_c01.jpg scan_box=2618,759,2872,856 size=700x267 on=G02
2026-12-02 09:04:50 UTC  CROP  P28 P28_c01.jpg scan_box=1658,891,2111,971 size=700x124 on=G02
2026-12-02 09:04:51 UTC  CROP  P29 P29_c01.jpg scan_box=1885,965,2369,1130 size=700x239 on=G03
2026-12-02 09:04:51 UTC  CROP  P30 P30_c01.jpg scan_box=1946,1145,2182,1243 size=700x291 on=G03
2026-12-02 09:04:51 UTC  CROP  P31 P31_c01.jpg scan_box=2044,1327,2446,1436 size=700x190 on=G04
2026-12-02 09:04:51 UTC  CROP  P32 P32_c01.jpg scan_box=1890,1481,2226,1586 size=700x219 on=G04
2026-12-02 09:04:51 UTC  CROP  P33 P33_c01.jpg scan_box=1683,1591,1892,1679 size=700x295 on=G04
2026-12-02 09:04:52 UTC  CROP  P34 P34_c01.jpg scan_box=1862,1671,2165,1791 size=700x277
2026-12-02 09:04:52 UTC  CROP  P34 P34_c02.jpg scan_box=2409,1660,2793,1793 size=700x242
2026-12-02 09:04:52 UTC  CROP  P36 P36_c01.jpg scan_box=1092,1115,1771,1514 size=700x411 on=G04
2026-12-02 09:04:52 UTC  CROP  P36 P36_c02.jpg scan_box=1382,1094,1968,1458 size=700x435 on=G03
2026-12-02 09:04:52 UTC  CROP  P37 P37_c01.jpg scan_box=2535,824,2940,1212 size=700x671 on=G03
2026-12-02 09:07:45 UTC  CROP  P36 P36_c03.jpg scan_box=1445,1170,2065,1559 size=700x439 on=G04
2026-12-02 09:08:58 UTC  READINGS  places=31 letters=59 seen_sha256=db54acb0651f72f48ed959f63df9df413e127d74c9ceafad08e6199f0a597ddf
2026-12-02 09:12:48 UTC  CROP  X01 X01_c01.jpg scan_box=386,953,575,1047 size=700x348 on=G03
2026-12-02 09:12:48 UTC  CROP  X02 X02_c01.jpg scan_box=2092,2093,2301,2202 size=700x365 on=G05
2026-12-02 09:15:37 UTC  APPLY  places=31 changed=23 page_sha256=aa73a8f099491046f3ddb4a78c49284e8f57ad39765e0479e1107d5f64ff596a answers_sha256=f2ba83d84879520fc8dd2da35487d2b97f8d59feddf3a1c6659fde19bf3d3ee0 unknown_commands=0
2026-12-02 09:15:37 UTC  DONE  all conditions hold
2026-12-02 09:34:10 UTC  DONE  all conditions hold
```
