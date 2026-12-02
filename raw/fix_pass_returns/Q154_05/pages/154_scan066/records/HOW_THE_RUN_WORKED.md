# How the run worked: Q154_05_154_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_05_154_066

Page: cote 154, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PLAIN | 3 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:27 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=32
2026-12-02 08:31:07 UTC  CROP  P01 P01_c01.jpg scan_box=415,208,1335,421 size=700x162
2026-12-02 08:31:07 UTC  CROP  P04 P04_c01.jpg scan_box=765,728,1152,860 size=700x239 on=G02
2026-12-02 08:31:07 UTC  CROP  P05 P05_c01.jpg scan_box=451,899,871,1018 size=700x198 on=G02
2026-12-02 08:31:08 UTC  CROP  P06 P06_c01.jpg scan_box=400,959,652,1055 size=700x267 on=G02
2026-12-02 08:31:08 UTC  CROP  P07 P07_c01.jpg scan_box=791,988,1020,1090 size=700x312 on=G02
2026-12-02 08:31:08 UTC  CROP  P09 P09_c01.jpg scan_box=1247,1069,1843,1178 size=700x128
2026-12-02 08:31:08 UTC  CROP  P11 P11_c01.jpg scan_box=130,1181,615,1318 size=700x198
2026-12-02 08:31:08 UTC  CROP  P13 P13_c01.jpg scan_box=580,1306,1099,1391 size=700x115
2026-12-02 08:31:09 UTC  CROP  P16 P16_c01.jpg scan_box=684,1526,880,1611 size=700x304 on=G03
2026-12-02 08:31:09 UTC  CROP  P18 P18_c01.jpg scan_box=1586,1625,1844,1721 size=700x260 on=G04
2026-12-02 08:31:09 UTC  CROP  P20 P20_c01.jpg scan_box=1379,1700,1889,1799 size=700x136 on=G04
2026-12-02 08:31:09 UTC  CROP  P22 P22_c01.jpg scan_box=182,1521,459,1642 size=700x306 on=G03
2026-12-02 08:31:09 UTC  CROP  P24 P24_c01.jpg scan_box=1652,67,2086,209 size=700x229 on=G01
2026-12-02 08:31:09 UTC  CROP  P26 P26_c01.jpg scan_box=2315,179,2640,307 size=700x276 on=G01
2026-12-02 08:31:10 UTC  CROP  P27 P27_c01.jpg scan_box=1625,535,2196,618 size=700x102 on=G01
2026-12-02 08:31:10 UTC  CROP  P29 P29_c01.jpg scan_box=2122,798,2289,885 size=700x365 on=G01
2026-12-02 08:31:10 UTC  CROP  P30 P30_c01.jpg scan_box=2205,587,2406,682 size=700x331 on=G01
2026-12-02 08:31:10 UTC  CROP  P31 P31_c01.jpg scan_box=2244,705,2414,789 size=700x346 on=G01
2026-12-02 08:31:10 UTC  CROP  P32 P32_c01.jpg scan_box=1859,601,2004,829 size=445x700 on=G01
2026-12-02 08:31:11 UTC  CROP  P33 P33_c01.jpg scan_box=2625,860,2829,1033 size=700x594 on=G02
2026-12-02 08:31:11 UTC  CROP  P37 P37_c01.jpg scan_box=2405,1178,2899,1312 size=700x190 on=G02
2026-12-02 08:31:11 UTC  CROP  P41 P41_c01.jpg scan_box=2633,2052,2954,2157 size=700x229
2026-12-02 08:32:13 UTC  READINGS  places=26 letters=50 seen_sha256=5b4f006e4291ae9d883c74a514fa3c588ecb57ecc438a7cd6ec678cb76f6c085
2026-12-02 08:33:40 UTC  CROP  P30 P30_c02.jpg scan_box=2093,529,2217,617 size=700x497 on=G01
2026-12-02 08:33:40 UTC  CROP  P36 P36_c01.jpg scan_box=2043,1233,2344,1343 size=700x256 on=G02
2026-12-02 08:33:40 UTC  CROP  X01 X01_c01.jpg scan_box=749,891,882,1004 size=700x595 on=G02
2026-12-02 08:33:40 UTC  CROP  X02 X02_c01.jpg scan_box=1650,291,2412,421 size=700x119 on=G01
2026-12-02 08:33:41 UTC  CROP  P39 P39_c01.jpg scan_box=2505,1424,2664,1507 size=700x365 on=G03
2026-12-02 08:34:09 UTC  CROP  P39 P39_c02.jpg scan_box=2626,1425,2726,1509 size=700x588 on=G03
2026-12-02 08:35:55 UTC  APPLY  places=26 changed=11 page_sha256=3728ed3e2d10f422a977a67225991f8c5765a8df297a579ebb2257affb57fcd9 answers_sha256=e6c77aee35acff7776290876c4e9f71cb1a86f2c51e5ade4f36b871f454c4ad1 unknown_commands=0
2026-12-02 08:35:55 UTC  DONE  all conditions hold
2026-12-02 09:07:45 UTC  DONE  all conditions hold
2026-12-02 09:08:20 UTC  DONE  all conditions hold
```
