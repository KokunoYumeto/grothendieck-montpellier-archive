# How the run worked: Q1_38_1_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_38_1_013

Page: cote 1, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 8 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 21 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:03 UTC  PLACES  places=31 pictures=7 his=10 placed_by_map=36
2026-12-02 09:05:49 UTC  CROP  P02 P02_c01.jpg scan_box=1549,101,1742,177 size=700x276
2026-12-02 09:05:49 UTC  CROP  P04 P04_c01.jpg scan_box=218,217,347,277 size=700x326
2026-12-02 09:05:50 UTC  CROP  P07 P07_c01.jpg scan_box=1087,302,1560,393 size=700x135
2026-12-02 09:05:50 UTC  CROP  P08 P08_c01.jpg scan_box=353,374,892,456 size=700x106
2026-12-02 09:05:50 UTC  CROP  P09 P09_c01.jpg scan_box=192,722,1320,821 size=700x61
2026-12-02 09:05:50 UTC  CROP  P10 P10_c01.jpg scan_box=281,737,1016,829 size=700x88
2026-12-02 09:05:50 UTC  CROP  P11 P11_c01.jpg scan_box=289,822,574,900 size=700x192
2026-12-02 09:05:50 UTC  CROP  P14 P14_c01.jpg scan_box=1331,911,1743,992 size=700x138
2026-12-02 09:05:51 UTC  CROP  P15 P15_c01.jpg scan_box=396,1016,923,1090 size=700x98
2026-12-02 09:05:51 UTC  CROP  P16 P16_c01.jpg scan_box=307,1064,422,1138 size=700x450
2026-12-02 09:05:51 UTC  CROP  P17 P17_c01.jpg scan_box=470,1151,729,1237 size=700x232
2026-12-02 09:05:51 UTC  CROP  P19 P19_c01.jpg scan_box=1263,1306,1423,1401 size=700x416
2026-12-02 09:05:51 UTC  CROP  P20 P20_c01.jpg scan_box=1429,1292,1725,1395 size=700x244
2026-12-02 09:05:52 UTC  CROP  P21 P21_c01.jpg scan_box=885,1478,1148,1575 size=700x258
2026-12-02 09:05:52 UTC  CROP  P23 P23_c01.jpg scan_box=1349,1560,1509,1637 size=700x337
2026-12-02 09:05:52 UTC  CROP  P24 P24_c01.jpg scan_box=1401,1660,1726,1744 size=700x181
2026-12-02 09:06:17 UTC  CROP  P25 P25_c01.jpg scan_box=1255,1790,1528,1967 size=700x454
2026-12-02 09:06:17 UTC  CROP  P26 P26_c01.jpg scan_box=371,1961,502,2030 size=700x369
2026-12-02 09:06:17 UTC  CROP  P27 P27_c01.jpg scan_box=1015,1947,1638,2084 size=700x154
2026-12-02 09:06:18 UTC  CROP  P29 P29_c01.jpg scan_box=407,2183,576,2276 size=700x385
2026-12-02 09:06:18 UTC  CROP  P30 P30_c01.jpg scan_box=617,2172,921,2303 size=700x302
2026-12-02 09:06:18 UTC  CROP  P31 P31_c01.jpg scan_box=272,2228,643,2352 size=700x234
2026-12-02 09:06:18 UTC  CROP  P32 P32_c01.jpg scan_box=576,2307,754,2393 size=700x338
2026-12-02 09:06:18 UTC  CROP  P33 P33_c01.jpg scan_box=385,2419,496,2469 size=700x315
2026-12-02 09:06:19 UTC  CROP  P34 P34_c01.jpg scan_box=1370,2396,1678,2473 size=700x175
2026-12-02 09:06:19 UTC  CROP  P37 P37_c01.jpg scan_box=12,25,215,658 size=224x700 on=page.jpg
2026-12-02 09:06:19 UTC  CROP  P37 P37_c02.jpg scan_box=12,640,215,1268 size=226x700 on=page.jpg
2026-12-02 09:06:19 UTC  CROP  P19 P19_c02.jpg scan_box=827,1321,1240,1400 size=700x134
2026-12-02 09:06:19 UTC  CROP  P01 P01_c01.jpg scan_box=765,71,1016,141 size=700x195
2026-12-02 09:06:20 UTC  CROP  P03 P03_c01.jpg scan_box=847,157,973,240 size=700x461
2026-12-02 09:06:20 UTC  CROP  P10 P10_c02.jpg scan_box=1316,715,1758,832 size=700x185 on=G03
2026-12-02 09:07:04 UTC  CROP  P37 P37_c03.jpg scan_box=34,111,120,232 size=498x700 on=page.jpg
2026-12-02 09:07:04 UTC  CROP  P08 P08_c02.jpg scan_box=1186,426,1567,526 size=700x184 on=G02
2026-12-02 09:07:04 UTC  CROP  P32 P32_c02.jpg scan_box=577,2334,743,2380 size=700x194 on=G06
2026-12-02 09:07:47 UTC  READINGS  places=31 letters=62 seen_sha256=12a20136bb5fa246bc77fb3e79326104696b07dbacf350f0699033d3bd518094
2026-12-02 09:09:20 UTC  CROP  P25 P25_c02.jpg scan_box=734,1828,1264,1938 size=700x145
2026-12-02 09:09:21 UTC  CROP  P27 P27_c02.jpg scan_box=750,1946,1251,2065 size=700x166
2026-12-02 09:09:21 UTC  CROP  X01 X01_c01.jpg scan_box=1282,1306,1416,1391 size=700x444 on=G04
2026-12-02 09:11:17 UTC  APPLY  places=31 changed=8 page_sha256=048188054bb294fdc37d333301c0b389d7933bb47285498783d7aafec673dbc3 answers_sha256=bcac9bcc90a25931069b5e1e95491b06df05f964857fd1f026a651313931c6bf unknown_commands=0
2026-12-02 09:11:18 UTC  DONE  all conditions hold
2026-12-02 09:35:29 UTC  DONE  all conditions hold
```
