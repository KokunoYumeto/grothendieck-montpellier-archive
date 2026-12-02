# How the run worked: Q14_18_14_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_18_14_003

Page: cote 14, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: P11 (none (G02 x1.00)).

## The log

```
2026-12-02 11:38:08 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=27
2026-12-02 11:39:25 UTC  CROP  P02 P02_c01.jpg scan_box=254,74,369,169 size=700x578 on=page.jpg
2026-12-02 11:39:25 UTC  CROP  P03 P03_c01.jpg scan_box=1248,57,1547,138 size=700x190
2026-12-02 11:39:26 UTC  CROP  P05 P05_c01.jpg scan_box=396,263,650,312 size=700x135
2026-12-02 11:39:26 UTC  CROP  P06 P06_c01.jpg scan_box=612,302,743,346 size=700x235
2026-12-02 11:39:26 UTC  CROP  P07 P07_c01.jpg scan_box=1183,258,1719,331 size=700x95
2026-12-02 11:39:26 UTC  CROP  P08 P08_c01.jpg scan_box=1415,305,1496,351 size=700x398
2026-12-02 11:39:26 UTC  CROP  P09 P09_c01.jpg scan_box=1531,380,1706,451 size=700x284
2026-12-02 11:39:26 UTC  CROP  P10 P10_c01.jpg scan_box=325,610,441,698 size=700x531
2026-12-02 11:39:27 UTC  CROP  P14 P14_c01.jpg scan_box=1015,824,1699,971 size=700x150
2026-12-02 11:39:27 UTC  CROP  P14 P14_c02.jpg scan_box=1021,967,1632,1084 size=700x134
2026-12-02 11:39:27 UTC  CROP  P15 P15_c01.jpg scan_box=743,1154,1204,1223 size=700x105 on=G03
2026-12-02 11:39:27 UTC  CROP  P16 P16_c01.jpg scan_box=1601,1120,1715,1211 size=700x559 on=G03
2026-12-02 11:39:45 UTC  CROP  P15 P15_c02.jpg scan_box=729,1123,1108,1192 size=700x127
2026-12-02 11:39:45 UTC  CROP  P17 P17_c01.jpg scan_box=379,1379,562,1464 size=700x325
2026-12-02 11:39:45 UTC  CROP  P20 P20_c01.jpg scan_box=1433,1499,1693,1624 size=700x337 on=G05
2026-12-02 11:39:45 UTC  CROP  P21 P21_c01.jpg scan_box=780,1649,1388,1765 size=700x134 on=G05
2026-12-02 11:39:46 UTC  CROP  P23 P23_c01.jpg scan_box=605,1903,702,1987 size=700x606
2026-12-02 11:39:46 UTC  CROP  P24 P24_c01.jpg scan_box=866,1853,1191,1977 size=700x267
2026-12-02 11:39:46 UTC  CROP  P25 P25_c01.jpg scan_box=315,2035,647,2131 size=700x202
2026-12-02 11:39:46 UTC  CROP  P28 P28_c01.jpg scan_box=11,2100,149,2206 size=700x538
2026-12-02 11:39:47 UTC  CROP  P29 P29_c01.jpg scan_box=35,1254,465,1575 size=700x523
2026-12-02 11:39:47 UTC  CROP  P30 P30_c01.jpg scan_box=18,1759,383,2149 size=655x700
2026-12-02 11:39:47 UTC  CROP  P31 P31_c01.jpg scan_box=1240,1704,1701,1938 size=700x355 on=G05
2026-12-02 11:41:06 UTC  READINGS  places=27 letters=51 seen_sha256=3f6bd70d35e2f099cca06ed1a029f23eaccbb6225c35c72ec51bb7f3a3459eba
2026-12-02 11:42:35 UTC  CROP  P04 P04_c01.jpg scan_box=878,204,1130,279 size=700x208
2026-12-02 11:42:35 UTC  CROP  P15 P15_c03.jpg scan_box=1064,1117,1305,1199 size=700x238
2026-12-02 11:42:35 UTC  CROP  P17 P17_c02.jpg scan_box=409,1372,605,1467 size=700x339 on=G03
2026-12-02 11:42:35 UTC  CROP  P30 P30_c02.jpg scan_box=221,1906,322,1997 size=700x631
2026-12-02 11:42:35 UTC  CROP  P31 P31_c02.jpg scan_box=1440,1683,1703,1752 size=700x184 on=G05
2026-12-02 11:42:36 UTC  CROP  P31 P31_c03.jpg scan_box=1277,1734,1675,1814 size=700x141 on=G05
2026-12-02 11:46:29 UTC  APPLY  places=27 changed=13 page_sha256=9143b66d16d7754d3718994bb2e55653c24c777a28b03fce6de14f434a15f4ac answers_sha256=1e86975743c60a7967abcc331ce6a5634f206c5c847416d096105978c3f32b61 unknown_commands=0
2026-12-02 11:46:29 UTC  DONE  all conditions hold
2026-12-02 12:16:50 UTC  DONE  all conditions hold
```
