# How the run worked: Q47_01_47_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_01_47_005

Page: cote 47, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 12:07:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:50 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=36
2026-12-03 12:01:01 UTC  CROP  P01 P01_c01.jpg scan_box=496,116,1303,225 size=700x95
2026-12-03 12:01:01 UTC  CROP  P02 P02_c01.jpg scan_box=323,240,475,309 size=700x318
2026-12-03 12:01:01 UTC  CROP  P03 P03_c01.jpg scan_box=1011,259,1566,320 size=700x77
2026-12-03 12:01:02 UTC  CROP  P04 P04_c01.jpg scan_box=1017,211,1352,273 size=700x130
2026-12-03 12:01:02 UTC  CROP  P04 P04_c02.jpg scan_box=1433,203,1586,269 size=700x302
2026-12-03 12:01:03 UTC  CROP  P05 P05_c01.jpg scan_box=293,303,531,384 size=700x238
2026-12-03 12:01:04 UTC  CROP  P07 P07_c01.jpg scan_box=659,310,804,396 size=700x415
2026-12-03 12:01:04 UTC  CROP  P08 P08_c01.jpg scan_box=801,272,988,351 size=700x296
2026-12-03 12:01:04 UTC  CROP  P09 P09_c01.jpg scan_box=900,412,1084,482 size=700x266
2026-12-03 12:01:05 UTC  CROP  P10 P10_c01.jpg scan_box=1209,413,1426,483 size=700x226
2026-12-03 12:01:05 UTC  CROP  P11 P11_c01.jpg scan_box=226,594,441,661 size=700x218
2026-12-03 12:01:06 UTC  CROP  P12 P12_c01.jpg scan_box=475,570,696,634 size=700x203
2026-12-03 12:01:06 UTC  CROP  P13 P13_c01.jpg scan_box=705,583,830,646 size=700x353
2026-12-03 12:01:07 UTC  CROP  P14 P14_c01.jpg scan_box=685,486,1093,577 size=700x156
2026-12-03 12:01:07 UTC  CROP  P15 P15_c01.jpg scan_box=1194,559,1556,625 size=700x128
2026-12-03 12:01:07 UTC  CROP  P16 P16_c01.jpg scan_box=209,671,552,777 size=700x216
2026-12-03 12:02:06 UTC  CROP  P17 P17_c01.jpg scan_box=618,675,809,747 size=700x264
2026-12-03 12:02:06 UTC  CROP  P18 P18_c01.jpg scan_box=820,618,972,723 size=700x484
2026-12-03 12:02:06 UTC  CROP  P19 P19_c01.jpg scan_box=974,601,1351,672 size=700x132
2026-12-03 12:02:07 UTC  CROP  P20 P20_c01.jpg scan_box=325,793,464,861 size=700x342
2026-12-03 12:02:07 UTC  CROP  P21 P21_c01.jpg scan_box=331,832,646,919 size=700x193
2026-12-03 12:02:08 UTC  CROP  P21 P21_c02.jpg scan_box=649,795,1208,904 size=700x136
2026-12-03 12:02:08 UTC  CROP  X01 X01_c01.jpg scan_box=1302,810,1489,912 size=700x382 on=G02
2026-12-03 12:02:09 UTC  CROP  P23 P23_c01.jpg scan_box=227,986,719,1094 size=700x154
2026-12-03 12:02:09 UTC  CROP  P25 P25_c01.jpg scan_box=243,1174,536,1260 size=700x205
2026-12-03 12:02:10 UTC  CROP  P26 P26_c01.jpg scan_box=433,1265,923,1368 size=700x147
2026-12-03 12:02:10 UTC  CROP  P28 P28_c01.jpg scan_box=431,1546,581,1617 size=700x331
2026-12-03 12:02:10 UTC  CROP  P30 P30_c01.jpg scan_box=942,1611,1152,1676 size=700x217
2026-12-03 12:02:11 UTC  CROP  P31 P31_c01.jpg scan_box=221,1811,461,1908 size=700x283
2026-12-03 12:02:11 UTC  CROP  P33 P33_c01.jpg scan_box=392,1876,507,1969 size=700x566
2026-12-03 12:02:12 UTC  CROP  P34 P34_c01.jpg scan_box=1075,1847,1359,1933 size=700x212
2026-12-03 12:02:12 UTC  CROP  P36 P36_c01.jpg scan_box=835,1949,927,2030 size=700x616
2026-12-03 12:02:13 UTC  CROP  P37 P37_c01.jpg scan_box=1422,105,1623,231 size=700x439 on=G01
2026-12-03 12:02:13 UTC  CROP  P38 P38_c01.jpg scan_box=11,152,292,593 size=446x700 on=page.jpg
2026-12-03 12:03:29 UTC  READINGS  places=31 letters=56 seen_sha256=7af8880da99df79486aab03ce806e2b6b75c15c5683d3e20bab2f963e890c5c1
2026-12-03 12:04:48 UTC  CROP  P12 P12_c02.jpg scan_box=548,578,602,627 size=700x635
2026-12-03 12:04:49 UTC  CROP  P21 P21_c03.jpg scan_box=1061,789,1208,875 size=700x410
2026-12-03 12:04:49 UTC  CROP  P23 P23_c02.jpg scan_box=295,999,472,1065 size=700x261
2026-12-03 12:04:50 UTC  CROP  P26 P26_c02.jpg scan_box=511,1276,643,1366 size=700x477
2026-12-03 12:04:50 UTC  CROP  X01 X01_c02.jpg scan_box=1106,1363,1288,1421 size=700x223 on=G05
2026-12-03 12:07:20 UTC  APPLY  places=31 changed=14 page_sha256=eb7d1c2817b8823268aaae9913b660e8dc28ee3f8df380d4c1d9a559a4f9c518 answers_sha256=74a8177101b6279ea0f8d24b18dc64e6a1639356820eac82118291929e64a1b6 unknown_commands=0
2026-12-03 12:07:21 UTC  DONE  all conditions hold
```
