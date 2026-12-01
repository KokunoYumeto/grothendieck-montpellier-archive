# How the run worked: FIXS06_34_024

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_024

Page: cote 34, scan 24. Written by tools/done.py from out/progress.log, 2026-12-01 10:49:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:45:25 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=0
2026-12-01 10:46:11 UTC  CROP  P01 P01_c01.jpg scan_box=669,59,800,130 size=700x379
2026-12-01 10:46:11 UTC  CROP  P02 P02_c01.jpg scan_box=1155,69,1527,136 size=700x126
2026-12-01 10:46:12 UTC  CROP  P03 P03_c01.jpg scan_box=1448,185,1618,257 size=700x296
2026-12-01 10:46:12 UTC  CROP  P04 P04_c01.jpg scan_box=847,127,1248,205 size=700x136
2026-12-01 10:46:12 UTC  CROP  P04 P04_c02.jpg scan_box=271,212,783,297 size=700x116
2026-12-01 10:46:12 UTC  CROP  P05 P05_c01.jpg scan_box=1354,207,1447,258 size=700x384
2026-12-01 10:46:13 UTC  CROP  P06 P06_c01.jpg scan_box=375,289,794,365 size=700x127
2026-12-01 10:46:13 UTC  CROP  P07 P07_c01.jpg scan_box=710,362,942,431 size=700x208
2026-12-01 10:46:13 UTC  CROP  P08 P08_c01.jpg scan_box=1207,335,1556,414 size=700x158
2026-12-01 10:46:14 UTC  CROP  P09 P09_c01.jpg scan_box=886,411,968,475 size=700x546
2026-12-01 10:46:14 UTC  CROP  P10 P10_c01.jpg scan_box=569,486,1089,562 size=700x102
2026-12-01 10:46:14 UTC  CROP  P10 P10_c02.jpg scan_box=942,582,1287,644 size=700x126 on=G01
2026-12-01 10:46:15 UTC  CROP  P11 P11_c01.jpg scan_box=621,594,1141,722 size=700x172 on=G02
2026-12-01 10:46:15 UTC  CROP  P11 P11_c02.jpg scan_box=1219,683,1422,770 size=700x300
2026-12-01 10:46:15 UTC  CROP  P12 P12_c01.jpg scan_box=809,759,1543,876 size=700x112
2026-12-01 10:46:19 UTC  CROP  P12 P12_c02.jpg scan_box=708,963,900,1058 size=700x346
2026-12-01 10:46:19 UTC  CROP  P12 P12_c03.jpg scan_box=1404,1021,1590,1113 size=700x346
2026-12-01 10:46:20 UTC  CROP  P13 P13_c01.jpg scan_box=1425,1405,1593,1474 size=700x288
2026-12-01 10:46:20 UTC  CROP  P14 P14_c01.jpg scan_box=457,1527,534,1586 size=700x536
2026-12-01 10:46:21 UTC  CROP  P15 P15_c01.jpg scan_box=872,1582,1044,1642 size=700x244
2026-12-01 10:46:23 UTC  CROP  P16 P16_c01.jpg scan_box=320,1791,440,1852 size=700x356
2026-12-01 10:46:23 UTC  CROP  P17 P17_c01.jpg scan_box=824,1748,1227,1843 size=700x165
2026-12-01 10:46:24 UTC  CROP  P18 P18_c01.jpg scan_box=321,1844,571,1941 size=700x272
2026-12-01 10:46:24 UTC  CROP  P19 P19_c01.jpg scan_box=991,1839,1538,1893 size=700x69
2026-12-01 10:46:26 UTC  CROP  P20 P20_c01.jpg scan_box=358,1948,433,1981 size=700x308
2026-12-01 10:46:28 UTC  CROP  P21 P21_c01.jpg scan_box=377,1986,488,2057 size=700x448
2026-12-01 10:46:29 UTC  CROP  P22 P22_c01.jpg scan_box=371,2055,451,2116 size=700x534
2026-12-01 10:46:31 UTC  CROP  P23 P23_c01.jpg scan_box=735,2004,888,2061 size=700x261
2026-12-01 10:46:32 UTC  CROP  P24 P24_c01.jpg scan_box=1457,2026,1589,2101 size=700x398
2026-12-01 10:47:03 UTC  CROP  P04 P04_c03.jpg scan_box=1251,137,1628,195 size=700x108
2026-12-01 10:47:04 UTC  CROP  P10 P10_c03.jpg scan_box=1071,481,1568,559 size=700x110
2026-12-01 10:47:04 UTC  CROP  P11 P11_c03.jpg scan_box=598,698,1192,804 size=700x125
2026-12-01 10:47:33 UTC  READINGS  places=24 letters=47 seen_sha256=252f87f87063f36c4724d0be483767a62ee21ebc760d532924587b913137e714
2026-12-01 10:49:09 UTC  APPLY  places=24 changed=9 page_sha256=d95f1367ac88457b5d85cd0230e1ff4afc5a1c14352ee789ec5691e6a9d4608a answers_sha256=44d6f5f8d0cfb2f57c5962d5d148484557bef32bcf1f69547e59d9ad21a47bd9 unknown_commands=0
2026-12-01 10:49:10 UTC  DONE  all conditions hold
```
