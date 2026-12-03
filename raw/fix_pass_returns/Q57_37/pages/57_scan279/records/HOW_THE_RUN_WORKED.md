# How the run worked: Q57_37_57_279

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_37_57_279

Page: cote 57, scan 279. Written by tools/done.py from out/progress.log, 2026-12-03 14:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:50 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=30
2026-12-03 14:26:38 UTC  CROP  P02 P02_c01.jpg scan_box=980,216,1346,351 size=700x258
2026-12-03 14:26:38 UTC  CROP  P04 P04_c01.jpg scan_box=1196,548,1282,624 size=700x619
2026-12-03 14:26:39 UTC  CROP  P05 P05_c01.jpg scan_box=657,613,824,698 size=700x356
2026-12-03 14:26:39 UTC  CROP  P06 P06_c01.jpg scan_box=795,600,890,702 size=652x700
2026-12-03 14:26:39 UTC  CROP  P07 P07_c01.jpg scan_box=949,613,1137,708 size=700x354
2026-12-03 14:26:40 UTC  CROP  P12 P12_c01.jpg scan_box=1327,775,1640,882 size=700x239
2026-12-03 14:26:40 UTC  CROP  P13 P13_c01.jpg scan_box=979,883,1137,979 size=700x425
2026-12-03 14:26:41 UTC  CROP  P13 P13_c02.jpg scan_box=1234,892,1350,978 size=700x519
2026-12-03 14:26:41 UTC  CROP  P14 P14_c01.jpg scan_box=1468,962,1593,1060 size=700x549
2026-12-03 14:26:41 UTC  CROP  P15 P15_c01.jpg scan_box=484,1024,1055,1089 size=700x80
2026-12-03 14:26:42 UTC  CROP  P17 P17_c01.jpg scan_box=685,1214,841,1318 size=700x467
2026-12-03 14:26:42 UTC  CROP  P18 P18_c01.jpg scan_box=951,1213,1572,1296 size=700x94
2026-12-03 14:26:43 UTC  CROP  P18 P18_c02.jpg scan_box=371,1329,827,1422 size=700x143
2026-12-03 14:26:43 UTC  CROP  P19 P19_c01.jpg scan_box=787,1412,1117,1517 size=700x223
2026-12-03 14:26:43 UTC  CROP  P20 P20_c01.jpg scan_box=577,1531,1147,1617 size=700x106
2026-12-03 14:26:44 UTC  CROP  P22 P22_c01.jpg scan_box=1263,1763,1503,1837 size=700x216
2026-12-03 14:26:44 UTC  CROP  P23 P23_c01.jpg scan_box=922,1830,1156,1905 size=700x224
2026-12-03 14:26:45 UTC  CROP  P24 P24_c01.jpg scan_box=628,1917,882,1987 size=700x193
2026-12-03 14:26:45 UTC  CROP  P26 P26_c01.jpg scan_box=1549,1983,1621,2060 size=655x700
2026-12-03 14:26:45 UTC  CROP  P27 P27_c01.jpg scan_box=404,2063,619,2128 size=700x212
2026-12-03 14:26:46 UTC  CROP  P29 P29_c01.jpg scan_box=1056,2041,1454,2128 size=700x153
2026-12-03 14:26:46 UTC  CROP  P31 P31_c01.jpg scan_box=1339,45,1651,209 size=700x368 on=G01
2026-12-03 14:26:47 UTC  CROP  P32 P32_c01.jpg scan_box=30,621,239,814 size=700x646 on=G03
2026-12-03 14:26:47 UTC  CROP  P33 P33_c01.jpg scan_box=63,1104,380,1240 size=700x300 on=G04
2026-12-03 14:26:48 UTC  CROP  P33 P33_c02.jpg scan_box=38,1253,351,1449 size=700x438 on=G04
2026-12-03 14:28:24 UTC  CROP  P20 P20_c02.jpg scan_box=372,1538,522,1638 size=700x467
2026-12-03 14:28:24 UTC  CROP  P05 P05_c02.jpg scan_box=735,614,842,685 size=700x464
2026-12-03 14:29:13 UTC  READINGS  places=24 letters=47 seen_sha256=c3099c800ff79c53d41b1ab530da70482f669ccd85c8f68959f17ba827a589a1
2026-12-03 14:30:49 UTC  CROP  X01 X01_c01.jpg scan_box=850,787,971,872 size=700x492 on=G03
2026-12-03 14:30:50 UTC  CROP  X02 X02_c01.jpg scan_box=1463,1980,1569,2056 size=700x502 on=G05
2026-12-03 14:31:08 UTC  CROP  X03 X03_c01.jpg scan_box=1044,2052,1135,2118 size=700x508 on=G05
2026-12-03 14:33:46 UTC  APPLY  places=24 changed=17 page_sha256=62b0426397e047b6c543052c88edeaefb70dec54bb1a3600b7022bb7c03bf6c1 answers_sha256=a8695fb7430a5b98b2a7911bf3c528b740072b08ece89359f008538bbe9d685a unknown_commands=0
2026-12-03 14:33:46 UTC  DONE  all conditions hold
2026-12-03 14:43:50 UTC  DONE  all conditions hold
```
