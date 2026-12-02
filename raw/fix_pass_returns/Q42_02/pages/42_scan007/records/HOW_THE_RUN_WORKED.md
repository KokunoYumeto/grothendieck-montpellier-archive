# How the run worked: Q42_02_42_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q42_02_42_007

Page: cote 42, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 7 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:27 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=28
2026-12-02 08:19:55 UTC  CROP  P01 P01_c01.jpg scan_box=244,68,534,237 size=700x408 on=page.jpg
2026-12-02 08:21:01 UTC  CROP  P02 P02_c01.jpg scan_box=259,129,401,233 size=700x513 on=page.jpg
2026-12-02 08:21:01 UTC  CROP  P03 P03_c01.jpg scan_box=1381,202,1622,281 size=700x229
2026-12-02 08:21:01 UTC  CROP  P04 P04_c01.jpg scan_box=293,310,378,405 size=626x700
2026-12-02 08:21:01 UTC  CROP  P05 P05_c01.jpg scan_box=995,377,1648,481 size=700x111
2026-12-02 08:21:01 UTC  CROP  P06 P06_c01.jpg scan_box=318,590,434,672 size=700x495
2026-12-02 08:21:02 UTC  CROP  P07 P07_c01.jpg scan_box=1149,573,1356,683 size=700x372
2026-12-02 08:21:02 UTC  CROP  P08 P08_c01.jpg scan_box=426,917,549,991 size=700x421
2026-12-02 08:21:02 UTC  CROP  P09 P09_c01.jpg scan_box=721,993,955,1070 size=700x230
2026-12-02 08:21:02 UTC  CROP  P10 P10_c01.jpg scan_box=898,1100,1343,1189 size=700x140
2026-12-02 08:21:02 UTC  CROP  P11 P11_c01.jpg scan_box=971,1183,1190,1278 size=700x304
2026-12-02 08:21:02 UTC  CROP  P12 P12_c01.jpg scan_box=387,1286,533,1403 size=700x561
2026-12-02 08:21:02 UTC  CROP  P13 P13_c01.jpg scan_box=725,1284,881,1409 size=700x561
2026-12-02 08:21:03 UTC  CROP  P14 P14_c01.jpg scan_box=359,1479,605,1597 size=700x336 on=G03
2026-12-02 08:21:03 UTC  CROP  P15 P15_c01.jpg scan_box=1063,1435,1630,1598 size=700x201
2026-12-02 08:21:03 UTC  CROP  P16 P16_c01.jpg scan_box=1019,1587,1098,1666 size=700x700
2026-12-02 08:21:03 UTC  CROP  P17 P17_c01.jpg scan_box=1333,1594,1674,1682 size=700x181
2026-12-02 08:21:03 UTC  CROP  P19 P19_c01.jpg scan_box=372,1750,899,1860 size=700x146
2026-12-02 08:21:03 UTC  CROP  P20 P20_c01.jpg scan_box=1007,1725,1637,1855 size=700x144
2026-12-02 08:21:04 UTC  CROP  P21 P21_c01.jpg scan_box=908,1844,1349,1937 size=700x148
2026-12-02 08:21:04 UTC  CROP  P22 P22_c01.jpg scan_box=514,1928,731,2019 size=700x294
2026-12-02 08:21:04 UTC  CROP  P23 P23_c01.jpg scan_box=1138,1929,1293,2017 size=700x397
2026-12-02 08:21:04 UTC  CROP  P24 P24_c01.jpg scan_box=543,2007,792,2081 size=700x208
2026-12-02 08:21:04 UTC  CROP  P25 P25_c01.jpg scan_box=878,1987,1229,2074 size=700x174
2026-12-02 08:21:04 UTC  CROP  P26 P26_c01.jpg scan_box=1314,2008,1443,2078 size=700x380
2026-12-02 08:21:04 UTC  CROP  P27 P27_c01.jpg scan_box=1490,2007,1655,2077 size=700x297
2026-12-02 08:21:05 UTC  CROP  P29 P29_c01.jpg scan_box=606,2076,786,2143 size=700x261
2026-12-02 08:21:05 UTC  CROP  P30 P30_c01.jpg scan_box=1054,2079,1654,2146 size=700x78
2026-12-02 08:26:29 UTC  CROP  P05 P05_c02.jpg scan_box=1007,391,1354,463 size=700x145
2026-12-02 08:26:29 UTC  CROP  P15 P15_c02.jpg scan_box=1174,1452,1329,1506 size=700x244
2026-12-02 08:27:51 UTC  READINGS  places=29 letters=58 seen_sha256=efe398757d8e1276966e0821c9f1e95d7308f913815cc33a66cbde5c45070a64
2026-12-02 08:30:24 UTC  CROP  P02 P02_c02.jpg scan_box=431,95,523,195 size=644x700 on=page.jpg
2026-12-02 08:46:32 UTC  APPLY  places=29 changed=14 page_sha256=7e93c41bbe141860a9984af83186da0e8499be9be9cbd8f8384729ec54d52e0e answers_sha256=5a2d00044a5ce8dff6a05c297fdfebe82acb7c02fcc02d698bcfb4746dd3bc6c unknown_commands=0
2026-12-02 08:46:32 UTC  DONE  all conditions hold
2026-12-02 08:47:48 UTC  DONE  all conditions hold
```
