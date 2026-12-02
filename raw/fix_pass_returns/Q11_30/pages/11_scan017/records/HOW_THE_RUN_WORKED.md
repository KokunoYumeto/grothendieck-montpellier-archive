# How the run worked: Q11_30_11_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_30_11_017

Page: cote 11, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:35 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=28
2026-12-02 08:51:42 UTC  CROP  P01 P01_c01.jpg scan_box=243,18,466,124 size=700x333
2026-12-02 08:51:42 UTC  CROP  P03 P03_c01.jpg scan_box=397,249,543,318 size=700x331
2026-12-02 08:51:42 UTC  CROP  P05 P05_c01.jpg scan_box=408,431,545,478 size=700x240
2026-12-02 08:51:42 UTC  CROP  P08 P08_c01.jpg scan_box=378,496,866,588 size=700x132
2026-12-02 08:51:42 UTC  CROP  P09 P09_c01.jpg scan_box=290,734,664,844 size=700x206
2026-12-02 08:51:43 UTC  CROP  P10 P10_c01.jpg scan_box=1403,721,1704,818 size=700x226
2026-12-02 08:51:43 UTC  CROP  P11 P11_c01.jpg scan_box=733,807,1114,884 size=700x141
2026-12-02 08:51:43 UTC  CROP  P12 P12_c01.jpg scan_box=1059,987,1205,1054 size=700x321
2026-12-02 08:51:43 UTC  CROP  P14 P14_c01.jpg scan_box=674,1103,907,1199 size=700x288
2026-12-02 08:51:44 UTC  CROP  P15 P15_c01.jpg scan_box=950,1108,1114,1176 size=700x290
2026-12-02 08:51:44 UTC  CROP  P16 P16_c01.jpg scan_box=541,1224,874,1409 size=700x389
2026-12-02 08:51:44 UTC  CROP  P17 P17_c01.jpg scan_box=292,1452,427,1523 size=700x368
2026-12-02 08:51:44 UTC  CROP  P19 P19_c01.jpg scan_box=615,1463,1182,1577 size=700x141
2026-12-02 08:51:44 UTC  CROP  P22 P22_c01.jpg scan_box=1179,1593,1321,1674 size=700x399
2026-12-02 08:51:44 UTC  CROP  P23 P23_c01.jpg scan_box=1422,1583,1595,1662 size=700x320
2026-12-02 08:51:45 UTC  CROP  P24 P24_c01.jpg scan_box=538,1768,815,1880 size=700x283
2026-12-02 08:51:45 UTC  CROP  P24 P24_c02.jpg scan_box=845,1771,1083,1871 size=700x294
2026-12-02 08:51:45 UTC  CROP  P25 P25_c01.jpg scan_box=503,1857,979,1974 size=700x172
2026-12-02 08:51:45 UTC  CROP  P25 P25_c02.jpg scan_box=989,1848,1238,1950 size=700x287
2026-12-02 08:51:45 UTC  CROP  P26 P26_c01.jpg scan_box=96,1776,361,2044 size=692x700
2026-12-02 08:51:45 UTC  CROP  P27 P27_c01.jpg scan_box=136,2025,315,2206 size=692x700
2026-12-02 08:51:45 UTC  CROP  P28 P28_c01.jpg scan_box=426,1973,980,2081 size=700x136
2026-12-02 08:51:46 UTC  CROP  P28 P28_c02.jpg scan_box=1336,1946,1720,2037 size=700x166
2026-12-02 08:51:46 UTC  CROP  P28 P28_c03.jpg scan_box=1306,2087,1663,2156 size=700x135
2026-12-02 08:51:46 UTC  CROP  P29 P29_c01.jpg scan_box=35,416,256,535 size=700x377 on=page.jpg
2026-12-02 08:54:26 UTC  CROP  P28 P28_c04.jpg scan_box=424,2058,758,2145 size=700x182
2026-12-02 08:54:27 UTC  CROP  P30 P30_c01.jpg scan_box=1315,2146,1542,2206 size=700x185 on=G05
2026-12-02 08:55:29 UTC  READINGS  places=23 letters=42 seen_sha256=4129f56b2e3123cd550cfe020b4c5b86d2718c28cdab7a3a9ae956c8367349a2
2026-12-02 08:57:49 UTC  CROP  P30 P30_c02.jpg scan_box=127,1777,339,1844 size=700x221 on=G05
2026-12-02 08:59:52 UTC  APPLY  places=23 changed=13 page_sha256=de92a016750c7311a73bfd7b565abba3cc7758efa7d596efd98d1c7ac8a1cd2c answers_sha256=5a5ef30207b661521da7af3085c58e89df65930c390edf5d5678ef213200de43 unknown_commands=0
2026-12-02 08:59:52 UTC  DONE  all conditions hold
2026-12-02 09:28:00 UTC  DONE  all conditions hold
```
