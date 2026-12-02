# How the run worked: Q84_10_84_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_10_84_180

Page: cote 84, scan 180. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 15 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: P02 (none (G01 x0.86)), P05 (none (G01 x0.86)).

## The log

```
2026-12-02 09:39:26 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=26
2026-12-02 09:40:15 UTC  CROP  P01 P01_c01.jpg scan_box=251,20,614,155 size=700x260
2026-12-02 09:40:15 UTC  CROP  P01 P01_c02.jpg scan_box=538,74,876,216 size=700x294
2026-12-02 09:40:15 UTC  CROP  P03 P03_c01.jpg scan_box=1149,39,1493,197 size=700x322
2026-12-02 09:40:15 UTC  CROP  P03 P03_c02.jpg scan_box=1459,143,1658,260 size=700x412
2026-12-02 09:40:16 UTC  CROP  P04 P04_c01.jpg scan_box=483,322,913,456 size=700x218
2026-12-02 09:40:16 UTC  CROP  P06 P06_c01.jpg scan_box=1124,256,1512,430 size=700x314
2026-12-02 09:40:16 UTC  CROP  P06 P06_c02.jpg scan_box=1140,435,1683,622 size=700x241
2026-12-02 09:40:16 UTC  CROP  P07 P07_c01.jpg scan_box=112,686,445,777 size=700x191
2026-12-02 09:40:16 UTC  CROP  P08 P08_c01.jpg scan_box=479,680,703,769 size=700x278
2026-12-02 09:40:16 UTC  CROP  P09 P09_c01.jpg scan_box=706,658,1401,747 size=700x90
2026-12-02 09:40:17 UTC  CROP  P10 P10_c01.jpg scan_box=274,752,573,884 size=700x309
2026-12-02 09:40:17 UTC  CROP  P11 P11_c01.jpg scan_box=590,807,881,877 size=700x168
2026-12-02 09:40:17 UTC  CROP  P12 P12_c01.jpg scan_box=934,801,1057,869 size=700x387
2026-12-02 09:40:17 UTC  CROP  P13 P13_c01.jpg scan_box=1060,778,1227,860 size=700x344
2026-12-02 09:40:17 UTC  CROP  P14 P14_c01.jpg scan_box=1335,773,1555,852 size=700x251
2026-12-02 09:40:17 UTC  CROP  P15 P15_c01.jpg scan_box=636,861,1110,950 size=700x131
2026-12-02 09:40:18 UTC  CROP  P15 P15_c02.jpg scan_box=1162,847,1588,952 size=700x173
2026-12-02 09:40:18 UTC  CROP  P16 P16_c01.jpg scan_box=791,963,942,1044 size=700x375
2026-12-02 09:40:18 UTC  CROP  P17 P17_c01.jpg scan_box=838,1024,1063,1127 size=700x320
2026-12-02 09:40:18 UTC  CROP  P17 P17_c02.jpg scan_box=1171,996,1441,1086 size=700x233
2026-12-02 09:40:18 UTC  CROP  P18 P18_c01.jpg scan_box=255,1211,373,1319 size=700x641
2026-12-02 09:40:19 UTC  CROP  P19 P19_c01.jpg scan_box=466,1279,686,1409 size=700x414
2026-12-02 09:40:19 UTC  CROP  P19 P19_c02.jpg scan_box=770,1266,1038,1399 size=700x347
2026-12-02 09:40:19 UTC  CROP  P20 P20_c01.jpg scan_box=505,1454,699,1573 size=700x429
2026-12-02 09:40:20 UTC  CROP  P20 P20_c02.jpg scan_box=940,1380,1673,1527 size=700x140
2026-12-02 09:40:20 UTC  CROP  P21 P21_c01.jpg scan_box=169,1517,910,1683 size=700x157
2026-12-02 09:40:20 UTC  CROP  P22 P22_c01.jpg scan_box=1044,1498,1672,1611 size=700x126
2026-12-02 09:40:20 UTC  CROP  P23 P23_c01.jpg scan_box=208,1651,804,1790 size=700x163
2026-12-02 09:40:20 UTC  CROP  P24 P24_c01.jpg scan_box=213,1705,751,1795 size=700x117
2026-12-02 09:40:21 UTC  CROP  P25 P25_c01.jpg scan_box=404,1749,1162,1862 size=700x104
2026-12-02 09:40:21 UTC  CROP  P26 P26_c01.jpg scan_box=333,1880,772,2002 size=700x195
2026-12-02 09:40:21 UTC  CROP  P26 P26_c02.jpg scan_box=682,1986,955,2167 size=700x464
2026-12-02 09:40:21 UTC  CROP  P26 P26_c03.jpg scan_box=1154,2046,1560,2155 size=700x188
2026-12-02 09:41:23 UTC  CROP  P17 P17_c03.jpg scan_box=1283,1083,1569,1161 size=700x191
2026-12-02 09:41:23 UTC  CROP  P22 P22_c02.jpg scan_box=786,1528,1074,1634 size=700x258 on=G03
2026-12-02 09:42:08 UTC  READINGS  places=26 letters=48 seen_sha256=69e4f1801a8ce9eba287aad3729e132b61b1ed1fc3236296ae599308d6121158
2026-12-02 09:45:00 UTC  APPLY  places=26 changed=21 page_sha256=81fc5fb370970853f702fab10f4a2145eacbb057f0dfab3fbd05d3488a070551 answers_sha256=0074cd1b740880f10e37b253f26cf5735146e062b6535cb628b329891221ac27 unknown_commands=0
2026-12-02 09:45:00 UTC  DONE  all conditions hold
2026-12-02 09:52:00 UTC  DONE  all conditions hold
```
