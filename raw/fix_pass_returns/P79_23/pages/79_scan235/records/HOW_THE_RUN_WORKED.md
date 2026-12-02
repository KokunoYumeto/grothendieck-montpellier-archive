# How the run worked: P79_23_79_235

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_23_79_235

Page: cote 79, scan 235. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 13 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: X01 (none (G04 x0.72)).

## The log

```
2026-12-02 08:01:04 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=36
2026-12-02 08:02:47 UTC  CROP  P01 P01_c01.jpg scan_box=325,160,573,255 size=700x268
2026-12-02 08:02:48 UTC  CROP  P02 P02_c01.jpg scan_box=558,189,679,227 size=700x220
2026-12-02 08:02:48 UTC  CROP  P03 P03_c01.jpg scan_box=1346,184,1676,269 size=700x180
2026-12-02 08:02:48 UTC  CROP  P04 P04_c01.jpg scan_box=406,216,1134,267 size=700x49
2026-12-02 08:02:48 UTC  CROP  P05 P05_c01.jpg scan_box=362,243,697,292 size=700x102
2026-12-02 08:02:48 UTC  CROP  P06 P06_c01.jpg scan_box=400,279,1210,333 size=700x47
2026-12-02 08:02:48 UTC  CROP  P07 P07_c01.jpg scan_box=1278,336,1677,450 size=700x200
2026-12-02 08:02:49 UTC  CROP  P07 P07_c02.jpg scan_box=921,598,1447,704 size=700x141
2026-12-02 08:02:49 UTC  CROP  P07 P07_c03.jpg scan_box=1431,593,1636,673 size=700x273
2026-12-02 08:02:49 UTC  CROP  P08 P08_c01.jpg scan_box=783,830,949,895 size=700x274
2026-12-02 08:02:49 UTC  CROP  P09 P09_c01.jpg scan_box=1065,952,1616,1064 size=700x142
2026-12-02 08:02:49 UTC  CROP  P09 P09_c02.jpg scan_box=1272,1044,1482,1109 size=700x217
2026-12-02 08:02:49 UTC  CROP  P09 P09_c03.jpg scan_box=870,1253,1520,1365 size=700x121
2026-12-02 08:03:30 UTC  CROP  P10 P10_c01.jpg scan_box=1143,1368,1275,1430 size=700x329
2026-12-02 08:03:30 UTC  CROP  P12 P12_c01.jpg scan_box=994,1454,1154,1536 size=700x359 on=G04
2026-12-02 08:03:30 UTC  CROP  P13 P13_c01.jpg scan_box=773,1518,1060,1595 size=700x188 on=G04
2026-12-02 08:03:30 UTC  CROP  P14 P14_c01.jpg scan_box=519,1595,1022,1704 size=700x152 on=G04
2026-12-02 08:03:30 UTC  CROP  P14 P14_c02.jpg scan_box=1020,1551,1343,1660 size=700x236 on=G04
2026-12-02 08:03:30 UTC  CROP  P16 P16_c01.jpg scan_box=359,1843,600,1924 size=700x235 on=G04
2026-12-02 08:03:31 UTC  CROP  P04 P04_c02.jpg scan_box=1013,212,1139,257 size=700x250
2026-12-02 08:03:31 UTC  CROP  P18 P18_c01.jpg scan_box=662,1792,1015,1877 size=700x169 on=G04
2026-12-02 08:03:31 UTC  CROP  P19 P19_c01.jpg scan_box=1029,1782,1128,1838 size=700x396 on=G04
2026-12-02 08:03:31 UTC  CROP  P21 P21_c01.jpg scan_box=521,1847,1074,1970 size=700x156 on=G04
2026-12-02 08:03:31 UTC  CROP  P22 P22_c01.jpg scan_box=1351,1790,1644,1891 size=700x241 on=G04
2026-12-02 08:03:31 UTC  CROP  P24 P24_c01.jpg scan_box=512,1938,828,2045 size=700x237
2026-12-02 08:03:57 UTC  CROP  P25 P25_c01.jpg scan_box=1186,1894,1560,1956 size=700x116
2026-12-02 08:03:57 UTC  CROP  P26 P26_c01.jpg scan_box=477,2018,679,2105 size=700x301
2026-12-02 08:03:57 UTC  CROP  P30 P30_c01.jpg scan_box=919,2068,1138,2142 size=700x237
2026-12-02 08:03:57 UTC  CROP  P31 P31_c01.jpg scan_box=382,2207,690,2311 size=700x236
2026-12-02 08:03:57 UTC  CROP  P32 P32_c01.jpg scan_box=1136,2120,1257,2190 size=700x405
2026-12-02 08:03:57 UTC  CROP  P33 P33_c01.jpg scan_box=1429,2079,1614,2156 size=700x291
2026-12-02 08:03:57 UTC  CROP  P34 P34_c01.jpg scan_box=691,2203,1046,2315 size=700x221
2026-12-02 08:03:57 UTC  CROP  P35 P35_c01.jpg scan_box=1072,2177,1352,2266 size=700x222
2026-12-02 08:03:58 UTC  CROP  P37 P37_c01.jpg scan_box=48,637,507,866 size=700x349
2026-12-02 08:03:58 UTC  CROP  P38 P38_c01.jpg scan_box=6,2016,416,2353 size=700x575
2026-12-02 08:05:27 UTC  READINGS  places=31 letters=62 seen_sha256=b6d7617850869a53c553cb14c409dd0e065ee5bc32cb57809457d984b9d6104d
2026-12-02 08:09:40 UTC  APPLY  places=31 changed=17 page_sha256=9c854910187e662408ba068b8b2c73c18be9f86621dff3164f975ae338852975 answers_sha256=4d1b23463c3c2dd8173af213d75094eaae57b65c301fc2ccf166dbc272357dd2 unknown_commands=0
2026-12-02 08:09:40 UTC  DONE  all conditions hold
2026-12-02 08:28:04 UTC  APPLY  places=31 changed=18 page_sha256=c8d535b3c7bbd28128311394a46989c74d3a9a40d7b1fa9833239cfd2c1dfb07 answers_sha256=4d1b23463c3c2dd8173af213d75094eaae57b65c301fc2ccf166dbc272357dd2 unknown_commands=0
2026-12-02 08:28:04 UTC  DONE  all conditions hold
2026-12-02 08:34:34 UTC  APPLY  places=31 changed=18 page_sha256=c8d535b3c7bbd28128311394a46989c74d3a9a40d7b1fa9833239cfd2c1dfb07 answers_sha256=4f1eee10640f35cab4388203d656b7013f8020700ccc917dcac27217035bee42 unknown_commands=0
2026-12-02 08:34:34 UTC  DONE  all conditions hold
2026-12-02 08:35:35 UTC  DONE  all conditions hold
```
