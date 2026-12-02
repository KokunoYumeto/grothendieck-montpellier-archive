# How the run worked: Q8_87_8_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_87_8_040

Page: cote 8, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 30 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 27 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:12 UTC  PLACES  places=37 pictures=4 his=0 placed_by_map=54
2026-12-02 09:06:02 UTC  CROP  P01 P01_c01.jpg scan_box=352,50,505,112 size=700x284
2026-12-02 09:06:02 UTC  CROP  P02 P02_c01.jpg scan_box=533,90,642,224 size=569x700
2026-12-02 09:06:02 UTC  CROP  P03 P03_c01.jpg scan_box=679,113,836,216 size=700x459
2026-12-02 09:06:02 UTC  CROP  P04 P04_c01.jpg scan_box=1038,142,1281,235 size=700x268
2026-12-02 09:06:03 UTC  CROP  P06 P06_c01.jpg scan_box=333,188,608,295 size=700x272
2026-12-02 09:06:03 UTC  CROP  P07 P07_c01.jpg scan_box=476,231,541,298 size=679x700
2026-12-02 09:06:03 UTC  CROP  P08 P08_c01.jpg scan_box=1137,202,1349,282 size=700x264
2026-12-02 09:06:03 UTC  CROP  P09 P09_c01.jpg scan_box=812,282,1044,355 size=700x220
2026-12-02 09:06:03 UTC  CROP  P12 P12_c01.jpg scan_box=1304,329,1658,439 size=700x218
2026-12-02 09:06:03 UTC  CROP  P14 P14_c01.jpg scan_box=309,447,668,609 size=700x316
2026-12-02 09:06:04 UTC  CROP  P14 P14_c02.jpg scan_box=690,476,1587,561 size=700x66
2026-12-02 09:06:04 UTC  CROP  P16 P16_c01.jpg scan_box=1257,520,1663,635 size=700x198
2026-12-02 09:06:04 UTC  CROP  P18 P18_c01.jpg scan_box=235,692,417,780 size=700x338
2026-12-02 09:06:04 UTC  CROP  P19 P19_c01.jpg scan_box=1202,630,1472,715 size=700x220
2026-12-02 09:06:04 UTC  CROP  P20 P20_c01.jpg scan_box=1013,680,1196,760 size=700x306
2026-12-02 09:06:04 UTC  CROP  P21 P21_c01.jpg scan_box=505,739,1172,820 size=700x85
2026-12-02 09:06:05 UTC  CROP  P21 P21_c02.jpg scan_box=510,803,1274,896 size=700x85
2026-12-02 09:06:05 UTC  CROP  P23 P23_c01.jpg scan_box=645,876,832,966 size=700x337
2026-12-02 09:06:05 UTC  CROP  P24 P24_c01.jpg scan_box=1150,843,1571,924 size=700x135
2026-12-02 09:06:05 UTC  CROP  P25 P25_c01.jpg scan_box=450,927,567,1023 size=700x574
2026-12-02 09:06:05 UTC  CROP  P27 P27_c01.jpg scan_box=718,1122,973,1208 size=700x236
2026-12-02 09:06:06 UTC  CROP  P28 P28_c01.jpg scan_box=896,1069,1569,1183 size=700x119
2026-12-02 09:06:06 UTC  CROP  P30 P30_c01.jpg scan_box=252,1247,382,1358 size=700x598
2026-12-02 09:06:06 UTC  CROP  P32 P32_c01.jpg scan_box=631,1217,749,1310 size=700x552
2026-12-02 09:06:06 UTC  CROP  P36 P36_c01.jpg scan_box=709,1361,820,1455 size=700x593
2026-12-02 09:06:06 UTC  CROP  P37 P37_c01.jpg scan_box=268,1455,539,1566 size=700x287
2026-12-02 09:06:07 UTC  CROP  P38 P38_c01.jpg scan_box=773,1435,882,1534 size=700x636
2026-12-02 09:06:07 UTC  CROP  P39 P39_c01.jpg scan_box=1100,1407,1414,1505 size=700x218
2026-12-02 09:06:07 UTC  CROP  P41 P41_c01.jpg scan_box=1008,1583,1110,1652 size=700x474
2026-12-02 09:06:07 UTC  CROP  P42 P42_c01.jpg scan_box=476,1707,621,1779 size=700x348
2026-12-02 09:06:07 UTC  CROP  P45 P45_c01.jpg scan_box=925,1748,1154,1830 size=700x251
2026-12-02 09:06:07 UTC  CROP  P46 P46_c01.jpg scan_box=711,1844,993,1930 size=700x213
2026-12-02 09:06:08 UTC  CROP  P47 P47_c01.jpg scan_box=1113,1834,1271,1902 size=700x301
2026-12-02 09:06:08 UTC  CROP  P48 P48_c01.jpg scan_box=1338,1807,1422,1883 size=700x633
2026-12-02 09:06:08 UTC  CROP  P49 P49_c01.jpg scan_box=291,1939,510,2015 size=700x243
2026-12-02 09:06:08 UTC  CROP  P52 P52_c01.jpg scan_box=1017,1962,1398,2081 size=700x219
2026-12-02 09:06:08 UTC  CROP  P53 P53_c01.jpg scan_box=497,2019,824,2122 size=700x220
2026-12-02 09:06:08 UTC  CROP  P54 P54_c01.jpg scan_box=1199,1983,1656,2085 size=700x156
2026-12-02 09:06:08 UTC  CROP  P56 P56_c01.jpg scan_box=8,728,325,1095 size=605x700 on=G03
2026-12-02 09:06:09 UTC  CROP  P56 P56_c02.jpg scan_box=0,950,500,1288 size=700x473 on=G03
2026-12-02 09:08:07 UTC  CROP  P56 P56_c03.jpg scan_box=215,657,551,1114 size=515x700 on=G03
2026-12-02 09:09:01 UTC  READINGS  places=37 letters=74 seen_sha256=c0b2bf09db699780c64d61fd71c4b1724ca9e75beeac9bbaed1b1de6d4d5fca3
2026-12-02 09:11:19 UTC  CROP  X01 X01_c01.jpg scan_box=1257,722,1671,799 size=700x130 on=G02
2026-12-02 09:14:01 UTC  APPLY  places=37 changed=10 page_sha256=fe9dc85efc9413c9fa823a922c65cabf36a3bb70d81410526763862eaaa65fd8 answers_sha256=c0d138d820001809ee86f58e7da287b20ba510192996363dbaaef1c336137a38 unknown_commands=0
2026-12-02 09:14:01 UTC  DONE  all conditions hold
2026-12-02 09:21:27 UTC  DONE  all conditions hold
```
