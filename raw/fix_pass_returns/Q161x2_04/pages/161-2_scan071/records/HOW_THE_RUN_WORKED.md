# How the run worked: Q161x2_04_161-2_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_04_161-2_071

Page: cote 161-2, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:36 UTC  PLACES  places=29 pictures=8 his=0 placed_by_map=39
2026-12-02 08:12:42 UTC  CROP  P01 P01_c01.jpg scan_box=228,166,315,227 size=700x491
2026-12-02 08:12:42 UTC  CROP  P03 P03_c01.jpg scan_box=671,308,892,450 size=700x450
2026-12-02 08:12:42 UTC  CROP  P03 P03_c02.jpg scan_box=910,299,1259,400 size=700x203
2026-12-02 08:12:43 UTC  CROP  P03 P03_c03.jpg scan_box=1383,299,1637,402 size=700x284
2026-12-02 08:12:43 UTC  CROP  P04 P04_c01.jpg scan_box=886,439,1209,514 size=700x163
2026-12-02 08:12:43 UTC  CROP  P07 P07_c01.jpg scan_box=1526,723,1705,784 size=700x239
2026-12-02 08:12:43 UTC  CROP  P08 P08_c01.jpg scan_box=247,787,535,873 size=700x209
2026-12-02 08:12:43 UTC  CROP  P09 P09_c01.jpg scan_box=610,791,714,850 size=700x397
2026-12-02 08:12:43 UTC  CROP  P10 P10_c01.jpg scan_box=737,790,1054,850 size=700x132
2026-12-02 08:12:43 UTC  CROP  P11 P11_c01.jpg scan_box=1051,760,1332,833 size=700x182
2026-12-02 08:12:44 UTC  CROP  P12 P12_c01.jpg scan_box=1237,812,1561,871 size=700x127
2026-12-02 08:12:44 UTC  CROP  P13 P13_c01.jpg scan_box=1482,831,1673,914 size=700x304
2026-12-02 08:12:44 UTC  CROP  P14 P14_c01.jpg scan_box=431,988,549,1070 size=700x486
2026-12-02 08:12:44 UTC  CROP  P15 P15_c01.jpg scan_box=881,972,1133,1051 size=700x219
2026-12-02 08:12:44 UTC  CROP  P16 P16_c01.jpg scan_box=1066,988,1681,1067 size=700x90
2026-12-02 08:12:44 UTC  CROP  P17 P17_c01.jpg scan_box=635,1051,735,1118 size=700x469
2026-12-02 08:12:44 UTC  CROP  P20 P20_c01.jpg scan_box=822,1102,998,1186 size=700x334
2026-12-02 08:13:17 UTC  CROP  P22 P22_c01.jpg scan_box=1354,1399,1674,1475 size=700x166
2026-12-02 08:13:17 UTC  CROP  P23 P23_c01.jpg scan_box=336,1467,557,1529 size=700x196
2026-12-02 08:13:17 UTC  CROP  P24 P24_c01.jpg scan_box=1083,1473,1390,1571 size=700x223
2026-12-02 08:13:17 UTC  CROP  P25 P25_c01.jpg scan_box=735,1543,824,1609 size=700x519
2026-12-02 08:13:17 UTC  CROP  P28 P28_c01.jpg scan_box=942,1588,1104,1668 size=700x346
2026-12-02 08:13:17 UTC  CROP  P31 P31_c01.jpg scan_box=1210,1659,1495,1767 size=700x265
2026-12-02 08:13:18 UTC  CROP  P32 P32_c01.jpg scan_box=1124,1749,1447,1841 size=700x199
2026-12-02 08:13:18 UTC  CROP  P33 P33_c01.jpg scan_box=290,1820,926,1886 size=700x73
2026-12-02 08:13:18 UTC  CROP  P35 P35_c01.jpg scan_box=1256,1898,1314,1948 size=700x603
2026-12-02 08:13:18 UTC  CROP  P36 P36_c01.jpg scan_box=1311,1884,1695,1979 size=700x173
2026-12-02 08:13:18 UTC  CROP  P38 P38_c01.jpg scan_box=779,2062,1178,2132 size=700x123
2026-12-02 08:13:18 UTC  CROP  P39 P39_c01.jpg scan_box=1259,2058,1705,2137 size=700x124
2026-12-02 08:13:19 UTC  CROP  P40 P40_c01.jpg scan_box=19,808,275,1025 size=700x593 on=page.jpg
2026-12-02 08:13:19 UTC  CROP  P41 P41_c01.jpg scan_box=15,1044,283,1433 size=482x700 on=page.jpg
2026-12-02 08:15:01 UTC  READINGS  places=29 letters=55 seen_sha256=13f7b2174b01e3a7ca00cc4a15cdc993eeb2d33121b7e0bf58fbdefd76319897
2026-12-02 08:16:58 UTC  CROP  P15 P15_c02.jpg scan_box=1165,985,1422,1063 size=700x212
2026-12-02 08:16:59 UTC  CROP  P24 P24_c02.jpg scan_box=1195,1522,1301,1579 size=700x376
2026-12-02 08:16:59 UTC  CROP  P36 P36_c02.jpg scan_box=1413,1889,1522,1941 size=700x334
2026-12-02 08:21:40 UTC  APPLY  places=29 changed=11 page_sha256=aa44b27a3ab35ff54294d1bde5f693f9814fe2975e4b2e2a7032da9d4aa35f45 answers_sha256=6ce40705197fb3651b26b075bbabd1bbb41be8bcceb3d5797ce8e37994698a45 unknown_commands=0
2026-12-02 08:21:40 UTC  DONE  all conditions hold
2026-12-02 08:55:05 UTC  DONE  all conditions hold
```
