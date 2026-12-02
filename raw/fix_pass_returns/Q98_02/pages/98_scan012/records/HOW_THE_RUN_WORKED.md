# How the run worked: Q98_02_98_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_02_98_012

Page: cote 98, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 12 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 5 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 14 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:08 UTC  PLACES  places=36 pictures=5 his=0 placed_by_map=50
2026-12-02 08:57:22 UTC  CROP  P01 P01_c01.jpg scan_box=997,112,1375,184 size=700x133
2026-12-02 08:57:23 UTC  CROP  P02 P02_c01.jpg scan_box=521,171,834,315 size=700x322
2026-12-02 08:57:24 UTC  CROP  P02 P02_c02.jpg scan_box=958,190,1603,312 size=700x132
2026-12-02 08:57:25 UTC  CROP  P02 P02_c03.jpg scan_box=1231,411,1687,526 size=700x177 on=G02
2026-12-02 08:57:26 UTC  CROP  P04 P04_c01.jpg scan_box=636,813,937,960 size=700x342 on=G02
2026-12-02 08:57:27 UTC  CROP  P05 P05_c01.jpg scan_box=1240,827,1488,945 size=700x333 on=G02
2026-12-02 08:57:28 UTC  CROP  P06 P06_c01.jpg scan_box=325,971,503,1066 size=700x374 on=G03
2026-12-02 08:57:29 UTC  CROP  P08 P08_c01.jpg scan_box=473,1082,908,1328 size=700x396 on=G03
2026-12-02 08:57:30 UTC  CROP  P09 P09_c01.jpg scan_box=665,1428,972,1525 size=700x221 on=G04
2026-12-02 08:57:31 UTC  CROP  P12 P12_c01.jpg scan_box=1564,1482,1667,1560 size=700x530 on=G04
2026-12-02 08:57:32 UTC  CROP  P13 P13_c01.jpg scan_box=344,1606,548,1705 size=700x340 on=G04
2026-12-02 08:57:33 UTC  CROP  P14 P14_c01.jpg scan_box=901,1571,1855,1759 size=700x138 on=G04
2026-12-02 08:57:34 UTC  CROP  P17 P17_c01.jpg scan_box=786,1793,1023,1887 size=700x278 on=G04
2026-12-02 08:57:35 UTC  CROP  P19 P19_c01.jpg scan_box=711,1967,1011,2044 size=700x180 on=G05
2026-12-02 08:57:36 UTC  CROP  P19 P19_c02.jpg scan_box=1121,2135,1346,2208 size=700x227 on=G05
2026-12-02 08:57:37 UTC  CROP  P21 P21_c01.jpg scan_box=2878,135,3219,237 size=700x209 on=G01
2026-12-02 08:57:38 UTC  CROP  P22 P22_c01.jpg scan_box=2277,325,2501,407 size=700x256 on=G01
2026-12-02 08:57:39 UTC  CROP  P23 P23_c01.jpg scan_box=2675,301,3355,399 size=700x101 on=G01
2026-12-02 08:58:43 UTC  CROP  P14 P14_c02.jpg scan_box=1441,1565,1855,1665 size=700x169 on=G04
2026-12-02 08:58:44 UTC  CROP  P24 P24_c01.jpg scan_box=2858,410,2966,510 size=700x648 on=G01
2026-12-02 08:58:45 UTC  CROP  P25 P25_c01.jpg scan_box=3161,418,3391,516 size=700x298 on=G01
2026-12-02 08:58:46 UTC  CROP  P27 P27_c01.jpg scan_box=2939,697,3289,784 size=700x174 on=G03
2026-12-02 08:58:47 UTC  CROP  P28 P28_c01.jpg scan_box=2202,826,2525,913 size=700x189 on=G03
2026-12-02 08:58:48 UTC  CROP  P29 P29_c01.jpg scan_box=3093,689,3461,779 size=700x171 on=G02
2026-12-02 08:58:49 UTC  CROP  P30 P30_c01.jpg scan_box=2939,994,3028,1118 size=502x700 on=G03
2026-12-02 08:58:50 UTC  CROP  P31 P31_c01.jpg scan_box=3164,997,3313,1095 size=700x460 on=G03
2026-12-02 08:58:50 UTC  CROP  P32 P32_c01.jpg scan_box=2816,1230,3027,1339 size=700x362 on=G04
2026-12-02 08:58:51 UTC  CROP  P33 P33_c01.jpg scan_box=2111,1355,2338,1448 size=700x287 on=G04
2026-12-02 08:58:52 UTC  CROP  P34 P34_c01.jpg scan_box=2873,1335,3109,1442 size=700x317 on=G04
2026-12-02 08:58:53 UTC  CROP  P36 P36_c01.jpg scan_box=2273,1406,3031,1562 size=700x144 on=G04
2026-12-02 08:58:54 UTC  CROP  P39 P39_c01.jpg scan_box=2248,1650,2582,1751 size=700x212 on=G04
2026-12-02 08:58:55 UTC  CROP  P40 P40_c01.jpg scan_box=2582,1640,3015,1762 size=700x197 on=G04
2026-12-02 08:58:56 UTC  CROP  P42 P42_c01.jpg scan_box=2955,1733,3281,1842 size=700x234 on=G04
2026-12-02 08:58:57 UTC  CROP  P43 P43_c01.jpg scan_box=2513,1830,2857,1929 size=700x201 on=G04
2026-12-02 08:58:58 UTC  CROP  P44 P44_c01.jpg scan_box=3005,1891,3321,1969 size=700x173 on=G05
2026-12-02 08:58:59 UTC  CROP  P46 P46_c01.jpg scan_box=2027,2106,2615,2186 size=700x95 on=G05
2026-12-02 08:59:00 UTC  CROP  P47 P47_c01.jpg scan_box=2605,2093,2923,2175 size=700x181 on=G05
2026-12-02 08:59:01 UTC  CROP  P48 P48_c01.jpg scan_box=3192,2083,3442,2166 size=700x232 on=G05
2026-12-02 08:59:02 UTC  CROP  P49 P49_c01.jpg scan_box=2003,2168,2305,2225 size=700x132 on=G05
2026-12-02 08:59:03 UTC  CROP  P50 P50_c01.jpg scan_box=2636,2159,2827,2213 size=700x198 on=G05
2026-12-02 09:01:13 UTC  READINGS  places=36 letters=70 seen_sha256=98578d6a655f731124e6ad64739915978ee114708ad4b17a055cb42d0732742c
2026-12-02 09:05:18 UTC  CROP  X01 X01_c01.jpg scan_box=2128,608,2285,674 size=700x294 on=G02
2026-12-02 09:07:54 UTC  APPLY  places=36 changed=21 page_sha256=5d733e4f976c108d0786d358df55df0e1d8a57e01402c26f8f02377782d4d4ca answers_sha256=39bdc242b3ecb535971016b409b1194d41ce581ed8b8f737d0eb810fcb919865 unknown_commands=0
2026-12-02 09:07:54 UTC  DONE  all conditions hold
2026-12-02 09:38:35 UTC  APPLY  places=36 changed=23 page_sha256=1739ead1ba53593fa827a082db662eaddc335c73d4e02efe758817bd69af376b answers_sha256=79dc9f8d2cc6c90bb5b7247c7c6789a40aeeda57a07cc2be8b8c0959b917931d unknown_commands=0
2026-12-02 09:38:35 UTC  DONE  all conditions hold
2026-12-02 09:39:34 UTC  DONE  all conditions hold
```
