# How the run worked: P70_10_70_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_10_70_106

Page: cote 70, scan 106. Written by tools/done.py from out/progress.log, 2026-12-01 18:38:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 7 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:30:41 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=23
2026-12-01 18:32:41 UTC  CROP  P01 P01_c01.jpg scan_box=1029,1045,1123,1437 size=168x700 on=page.jpg
2026-12-01 18:32:41 UTC  CROP  P02 P02_c01.jpg scan_box=1022,417,1075,757 size=109x700 on=G02
2026-12-01 18:32:42 UTC  CROP  P02 P02_c02.jpg scan_box=1017,832,1065,1090 size=130x700 on=G04
2026-12-01 18:32:42 UTC  CROP  P03 P03_c01.jpg scan_box=943,531,1011,1228 size=68x700 on=G03
2026-12-01 18:32:43 UTC  CROP  P04 P04_c01.jpg scan_box=854,131,926,475 size=147x700 on=G02
2026-12-01 18:32:44 UTC  CROP  P05 P05_c01.jpg scan_box=754,37,849,180 size=465x700
2026-12-01 18:32:45 UTC  CROP  P06 P06_c01.jpg scan_box=715,117,779,411 size=152x700
2026-12-01 18:32:46 UTC  CROP  P06 P06_c02.jpg scan_box=666,163,720,470 size=123x700 on=G02
2026-12-01 18:32:46 UTC  CROP  P07 P07_c01.jpg scan_box=704,654,834,1272 size=147x700 on=G03
2026-12-01 18:32:47 UTC  CROP  P08 P08_c01.jpg scan_box=622,562,713,759 size=323x700
2026-12-01 18:32:48 UTC  CROP  P09 P09_c01.jpg scan_box=585,1192,649,1438 size=182x700 on=G04
2026-12-01 18:32:48 UTC  CROP  P10 P10_c01.jpg scan_box=543,450,646,979 size=136x700
2026-12-01 18:32:49 UTC  CROP  P11 P11_c01.jpg scan_box=475,501,557,995 size=116x700
2026-12-01 18:33:14 UTC  CROP  P12 P12_c01.jpg scan_box=391,222,459,451 size=208x700 on=G02
2026-12-01 18:33:15 UTC  CROP  P13 P13_c01.jpg scan_box=406,538,499,1037 size=130x700
2026-12-01 18:33:15 UTC  CROP  P14 P14_c01.jpg scan_box=431,1223,482,1380 size=227x700 on=G04
2026-12-01 18:33:16 UTC  CROP  P17 P17_c01.jpg scan_box=249,429,313,671 size=185x700 on=G02
2026-12-01 18:33:16 UTC  CROP  P18 P18_c01.jpg scan_box=213,536,273,715 size=235x700 on=G02
2026-12-01 18:33:17 UTC  CROP  P19 P19_c01.jpg scan_box=162,608,230,1098 size=97x700
2026-12-01 18:33:17 UTC  CROP  P20 P20_c01.jpg scan_box=234,1086,290,1333 size=159x700 on=G04
2026-12-01 18:33:18 UTC  CROP  P21 P21_c01.jpg scan_box=113,475,192,725 size=221x700 on=G02
2026-12-01 18:33:18 UTC  CROP  P21 P21_c02.jpg scan_box=125,731,188,1146 size=106x700
2026-12-01 18:33:19 UTC  CROP  P22 P22_c01.jpg scan_box=68,1076,122,1458 size=99x700
2026-12-01 18:33:19 UTC  CROP  P23 P23_c01.jpg scan_box=2,832,76,1469 size=81x700
2026-12-01 18:33:21 UTC  CROP  P24 P24_c01.jpg scan_box=23,17,607,134 size=700x140 on=G01
2026-12-01 18:34:36 UTC  READINGS  places=22 letters=43 seen_sha256=44dba6b4361c45dbfc5d9813025dc06e45b45b4adbd940aa116dd68ab46caa86
2026-12-01 18:35:21 UTC  CROP  P01 P01_c02.jpg scan_box=1015,966,1077,1112 size=297x700 on=G04
2026-12-01 18:35:22 UTC  CROP  P13 P13_c02.jpg scan_box=414,417,476,611 size=224x700 on=G02
2026-12-01 18:35:23 UTC  CROP  P19 P19_c02.jpg scan_box=162,617,228,810 size=239x700
2026-12-01 18:35:24 UTC  CROP  P22 P22_c02.jpg scan_box=85,832,182,1392 size=121x700
2026-12-01 18:38:18 UTC  APPLY  places=22 changed=18 page_sha256=b15c8c0c286bbb075631b24f16a2663ba721580e0b8bf8aee5c668756fc45a84 answers_sha256=3efe4ca1e4ee97b5cb0e07732128f4620f828288658890645905032417a9a6f2 unknown_commands=0
2026-12-01 18:38:18 UTC  DONE  all conditions hold
```
