# How the run worked: Q137_16_137_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_16_137_079

Page: cote 137, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 12:41:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 14 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:23:36 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=36
2026-12-03 12:25:53 UTC  CROP  P02 P02_c01.jpg scan_box=558,229,701,300 size=700x348
2026-12-03 12:25:53 UTC  CROP  P03 P03_c01.jpg scan_box=328,527,620,627 size=700x240
2026-12-03 12:25:53 UTC  CROP  P04 P04_c01.jpg scan_box=850,639,1295,706 size=700x105
2026-12-03 12:25:53 UTC  CROP  P05 P05_c01.jpg scan_box=527,716,886,782 size=700x129
2026-12-03 12:25:53 UTC  CROP  P06 P06_c01.jpg scan_box=987,725,1366,805 size=700x148
2026-12-03 12:25:53 UTC  CROP  P08 P08_c01.jpg scan_box=369,851,549,941 size=700x350
2026-12-03 12:25:54 UTC  CROP  P10 P10_c01.jpg scan_box=591,1044,966,1127 size=700x155
2026-12-03 12:25:54 UTC  CROP  P11 P11_c01.jpg scan_box=1017,1074,1426,1154 size=700x137 on=G04
2026-12-03 12:25:54 UTC  CROP  P12 P12_c01.jpg scan_box=360,1232,596,1317 size=700x252
2026-12-03 12:25:54 UTC  CROP  P12 P12_c02.jpg scan_box=1017,1236,1169,1303 size=700x309
2026-12-03 12:25:54 UTC  CROP  P13 P13_c01.jpg scan_box=949,1313,1431,1384 size=700x103
2026-12-03 12:25:55 UTC  CROP  P14 P14_c01.jpg scan_box=850,1385,1061,1449 size=700x212
2026-12-03 12:25:55 UTC  CROP  P15 P15_c01.jpg scan_box=933,1459,1004,1529 size=700x690
2026-12-03 12:25:55 UTC  CROP  P21 P21_c01.jpg scan_box=681,1700,949,1774 size=700x193
2026-12-03 12:25:55 UTC  CROP  P22 P22_c01.jpg scan_box=483,1756,706,1825 size=700x217
2026-12-03 12:25:55 UTC  CROP  P23 P23_c01.jpg scan_box=585,1791,890,1854 size=700x145
2026-12-03 12:25:55 UTC  CROP  P25 P25_c01.jpg scan_box=951,1865,1085,1926 size=700x319
2026-12-03 12:25:56 UTC  CROP  P26 P26_c01.jpg scan_box=1112,1867,1429,1926 size=700x130
2026-12-03 12:25:56 UTC  CROP  P27 P27_c01.jpg scan_box=364,1925,434,1991 size=700x660
2026-12-03 12:25:56 UTC  CROP  P28 P28_c01.jpg scan_box=858,1923,1010,1980 size=700x262
2026-12-03 12:25:57 UTC  CROP  P30 P30_c01.jpg scan_box=728,1976,953,2056 size=700x249
2026-12-03 12:25:57 UTC  CROP  P31 P31_c01.jpg scan_box=1353,1977,1455,2049 size=700x494
2026-12-03 12:25:57 UTC  CROP  P32 P32_c01.jpg scan_box=603,2068,1016,2125 size=700x97
2026-12-03 12:25:57 UTC  CROP  P34 P34_c01.jpg scan_box=222,2116,447,2184 size=700x212
2026-12-03 12:25:57 UTC  CROP  P35 P35_c01.jpg scan_box=742,2129,954,2180 size=700x168
2026-12-03 12:25:57 UTC  CROP  P36 P36_c01.jpg scan_box=1070,2102,1307,2188 size=700x254
2026-12-03 12:28:37 UTC  READINGS  places=28 letters=53 seen_sha256=1d757833092f49c70e4f9cf89ce6b3520c8ab2899e48f84c491e767b8bc3d78c
2026-12-03 12:31:39 UTC  CROP  X01 X01_c01.jpg scan_box=943,766,1179,839 size=700x217 on=G04
2026-12-03 12:31:39 UTC  CROP  X02 X02_c01.jpg scan_box=200,1091,825,1181 size=700x101 on=G04
2026-12-03 12:31:39 UTC  CROP  P03 P03_c02.jpg scan_box=559,531,729,608 size=700x317
2026-12-03 12:31:39 UTC  CROP  P21 P21_c02.jpg scan_box=683,1708,794,1770 size=700x391
2026-12-03 12:31:39 UTC  CROP  P36 P36_c02.jpg scan_box=1211,2109,1308,2176 size=700x484
2026-12-03 12:32:48 UTC  CROP  X02 X02_c02.jpg scan_box=405,1107,811,1184 size=700x133 on=G04
2026-12-03 12:33:38 UTC  CROP  X03 X03_c01.jpg scan_box=1036,1904,1247,1974 size=700x232 on=G06
2026-12-03 12:37:13 UTC  APPLY  places=28 changed=21 page_sha256=e7b28bdcf260a513d3ff9f9f4eca67f3e927932a72c2ad97d098c88108234cd8 answers_sha256=0174eb5ece648c34122819d0ddce07210abfc58415fdf30336d142977d93d1c1 unknown_commands=0
2026-12-03 12:37:13 UTC  DONE  all conditions hold
2026-12-03 12:39:47 UTC  APPLY  places=28 changed=21 page_sha256=6f14c63cde62d8c0b34dc3c0ab8f17713570c1054ae8c8ec83aa85ce964f4cc8 answers_sha256=bca42841d2ad68f21f780986dbeacc0528a7269f0c6283683306564c0217f284 unknown_commands=0
2026-12-03 12:39:47 UTC  DONE  all conditions hold
2026-12-03 12:41:20 UTC  DONE  all conditions hold
```
