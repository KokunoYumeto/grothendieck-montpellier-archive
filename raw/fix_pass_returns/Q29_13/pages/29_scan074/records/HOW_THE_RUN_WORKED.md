# How the run worked: Q29_13_29_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_13_29_074

Page: cote 29, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:03 UTC  PLACES  places=24 pictures=4 his=4 placed_by_map=26
2026-12-03 15:25:59 UTC  CROP  P01 P01_c01.jpg scan_box=321,296,654,379 size=700x174
2026-12-03 15:26:00 UTC  CROP  P02 P02_c01.jpg scan_box=1202,302,1451,388 size=700x242
2026-12-03 15:26:01 UTC  CROP  P03 P03_c01.jpg scan_box=574,520,784,600 size=700x267
2026-12-03 15:26:02 UTC  CROP  P04 P04_c01.jpg scan_box=1267,601,1573,716 size=700x263
2026-12-03 15:26:03 UTC  CROP  P06 P06_c01.jpg scan_box=719,732,894,821 size=700x356
2026-12-03 15:26:03 UTC  CROP  P08 P08_c01.jpg scan_box=1331,742,1535,819 size=700x264
2026-12-03 15:26:04 UTC  CROP  P10 P10_c01.jpg scan_box=798,958,963,1015 size=700x242 on=G02
2026-12-03 15:26:05 UTC  CROP  P11 P11_c01.jpg scan_box=866,1052,1525,1154 size=700x108
2026-12-03 15:26:06 UTC  CROP  P12 P12_c01.jpg scan_box=690,1332,897,1424 size=700x311
2026-12-03 15:26:07 UTC  CROP  P13 P13_c01.jpg scan_box=1243,1337,1343,1415 size=700x546 on=G03
2026-12-03 15:26:07 UTC  CROP  P14 P14_c01.jpg scan_box=494,1451,782,1519 size=700x165
2026-12-03 15:26:08 UTC  CROP  P15 P15_c01.jpg scan_box=802,1444,869,1506 size=700x648
2026-12-03 15:26:08 UTC  CROP  P16 P16_c01.jpg scan_box=947,1450,1306,1523 size=700x142
2026-12-03 15:26:09 UTC  CROP  P17 P17_c01.jpg scan_box=407,1538,558,1608 size=700x325
2026-12-03 15:26:10 UTC  CROP  P18 P18_c01.jpg scan_box=661,1525,1159,1640 size=700x162
2026-12-03 15:26:10 UTC  CROP  P19 P19_c01.jpg scan_box=446,1653,719,1747 size=700x241
2026-12-03 15:26:11 UTC  CROP  P20 P20_c01.jpg scan_box=582,1751,833,1817 size=700x184
2026-12-03 15:26:12 UTC  CROP  P21 P21_c01.jpg scan_box=1084,1739,1346,1820 size=700x216
2026-12-03 15:26:13 UTC  CROP  P22 P22_c01.jpg scan_box=1478,1747,1557,1810 size=700x558
2026-12-03 15:26:13 UTC  CROP  P23 P23_c01.jpg scan_box=594,1848,776,1923 size=700x288
2026-12-03 15:26:14 UTC  CROP  P24 P24_c01.jpg scan_box=1005,1841,1478,1926 size=700x126
2026-12-03 15:26:15 UTC  CROP  P25 P25_c01.jpg scan_box=1072,1942,1151,1993 size=700x452
2026-12-03 15:26:15 UTC  CROP  P26 P26_c01.jpg scan_box=1513,2012,1665,2092 size=700x368
2026-12-03 15:27:57 UTC  CROP  P18 P18_c02.jpg scan_box=671,1539,859,1636 size=700x361
2026-12-03 15:27:57 UTC  CROP  P18 P18_c03.jpg scan_box=846,1549,943,1600 size=700x368
2026-12-03 15:27:58 UTC  CROP  P24 P24_c02.jpg scan_box=1191,1864,1284,1911 size=700x354
2026-12-03 15:29:17 UTC  READINGS  places=24 letters=48 seen_sha256=5f5371ea92cd361317b1f1cb27244a3d49c9115fbd9e4928b8047a05fca95263
2026-12-03 15:31:26 UTC  CROP  P26 P26_c02.jpg scan_box=1370,1994,1666,2122 size=700x303
2026-12-03 15:31:27 UTC  CROP  X01 X01_c01.jpg scan_box=974,1931,1155,2002 size=700x275 on=G04
2026-12-03 15:34:04 UTC  APPLY  places=24 changed=15 page_sha256=d0f4621dae9d6c0db7b297dc130d32a049821a4b4ba03afe817d572ed0ab0e30 answers_sha256=df8cb81b0751146dbb53170a4d8e4ca1f52a51e69c1af9919086541f1bbf9a06 unknown_commands=0
2026-12-03 15:34:05 UTC  DONE  all conditions hold
```
