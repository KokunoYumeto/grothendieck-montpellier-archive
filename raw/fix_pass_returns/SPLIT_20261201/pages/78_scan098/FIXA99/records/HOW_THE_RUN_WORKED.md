# How the run worked: FIXA99_78_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_098

Page: cote 78, scan 98. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:15:51 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=17
2026-12-01 15:16:35 UTC  CROP  P01 P01_c01.jpg scan_box=738,67,909,166 size=700x405
2026-12-01 15:16:35 UTC  CROP  P02 P02_c01.jpg scan_box=1438,28,1641,177 size=700x514
2026-12-01 15:16:35 UTC  CROP  P04 P04_c01.jpg scan_box=953,285,1057,405 size=607x700
2026-12-01 15:16:36 UTC  CROP  P06 P06_c01.jpg scan_box=409,539,494,635 size=620x700
2026-12-01 15:16:36 UTC  CROP  P07 P07_c01.jpg scan_box=1038,622,1146,722 size=700x648
2026-12-01 15:16:36 UTC  CROP  P08 P08_c01.jpg scan_box=571,764,848,878 size=700x288
2026-12-01 15:16:36 UTC  CROP  P08 P08_c02.jpg scan_box=1127,753,1249,836 size=700x476
2026-12-01 15:16:36 UTC  CROP  P10 P10_c01.jpg scan_box=576,973,1014,1075 size=700x163
2026-12-01 15:16:36 UTC  CROP  P10 P10_c02.jpg scan_box=580,1103,880,1222 size=700x278
2026-12-01 15:16:36 UTC  CROP  P11 P11_c01.jpg scan_box=779,1288,1002,1367 size=700x248 on=G03
2026-12-01 15:16:36 UTC  CROP  P13 P13_c01.jpg scan_box=1091,1327,1165,1413 size=602x700
2026-12-01 15:16:36 UTC  CROP  P14 P14_c01.jpg scan_box=959,1426,1042,1506 size=700x675
2026-12-01 15:16:36 UTC  CROP  P15 P15_c01.jpg scan_box=555,1542,1042,1663 size=700x174
2026-12-01 15:16:36 UTC  CROP  P16 P16_c01.jpg scan_box=656,1686,744,1764 size=700x620
2026-12-01 15:16:36 UTC  CROP  P18 P18_c01.jpg scan_box=415,1792,507,1895 size=625x700
2026-12-01 15:16:36 UTC  CROP  P19 P19_c01.jpg scan_box=937,1797,1028,1872 size=700x577
2026-12-01 15:16:37 UTC  CROP  P20 P20_c01.jpg scan_box=287,1909,379,1979 size=700x533
2026-12-01 15:16:37 UTC  CROP  P21 P21_c01.jpg scan_box=578,2061,774,2167 size=700x379
2026-12-01 15:16:37 UTC  CROP  P21 P21_c02.jpg scan_box=879,2064,1214,2168 size=700x217
2026-12-01 15:16:37 UTC  CROP  P22 P22_c01.jpg scan_box=842,2160,1118,2304 size=700x365 on=page.jpg
2026-12-01 15:16:37 UTC  CROP  P22 P22_c02.jpg scan_box=451,2172,667,2304 size=700x428 on=page.jpg
2026-12-01 15:16:49 UTC  CROP  P24 P24_c01.jpg scan_box=11,964,256,1603 size=268x700 on=page.jpg
2026-12-01 15:16:49 UTC  CROP  P24 P24_c02.jpg scan_box=11,438,256,1017 size=296x700 on=page.jpg
2026-12-01 15:16:49 UTC  CROP  P24 P24_c03.jpg scan_box=11,11,256,498 size=352x700 on=page.jpg
2026-12-01 15:17:29 UTC  READINGS  places=18 letters=28 seen_sha256=073465fd5446ed379a0a12e5f4692587bb45153a2993f16e5d991f09d160b022
2026-12-01 15:17:43 UTC  CROP  P10 P10_c03.jpg scan_box=648,986,762,1067 size=700x497
2026-12-01 15:17:43 UTC  CROP  P21 P21_c03.jpg scan_box=1030,2088,1138,2152 size=700x415
2026-12-01 15:17:43 UTC  CROP  P15 P15_c02.jpg scan_box=731,1556,862,1639 size=700x444
2026-12-01 15:17:43 UTC  CROP  P04 P04_c02.jpg scan_box=1057,323,1176,386 size=700x371
2026-12-01 15:17:43 UTC  CROP  P07 P07_c02.jpg scan_box=1007,629,1131,735 size=700x598
2026-12-01 15:17:45 UTC  CROP  P24 P24_c04.jpg scan_box=23,314,104,610 size=192x700 on=page.jpg
2026-12-01 15:17:45 UTC  CROP  P24 P24_c05.jpg scan_box=95,23,192,347 size=210x700 on=page.jpg
2026-12-01 15:17:45 UTC  CROP  P24 P24_c06.jpg scan_box=27,43,104,407 size=148x700 on=page.jpg
2026-12-01 15:17:45 UTC  CROP  P24 P24_c07.jpg scan_box=99,1335,192,1575 size=271x700 on=page.jpg
2026-12-01 15:19:35 UTC  APPLY  places=18 changed=7 page_sha256=8947d2cea96570691f9280180b6dec1a9f6a998b43e9c0eb6da42d8647e8e0fa answers_sha256=110b15e4e9fc087787c1e3683ba127f1316e5051c356bee099a5186f808493f7 unknown_commands=0
2026-12-01 15:19:35 UTC  DONE  all conditions hold
2026-12-01 15:39:09 UTC  DONE  all conditions hold
```
