# How the run worked: P78_09_78_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_09_78_044

Page: cote 78, scan 44. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:40:34 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=16
2026-12-01 18:41:27 UTC  CROP  P01 P01_c01.jpg scan_box=1451,489,1579,559 size=700x383
2026-12-01 18:41:27 UTC  CROP  P02 P02_c01.jpg scan_box=1408,500,1496,639 size=443x700
2026-12-01 18:41:28 UTC  CROP  P04 P04_c01.jpg scan_box=1319,659,1564,796 size=700x391
2026-12-01 18:41:28 UTC  CROP  P05 P05_c01.jpg scan_box=1460,731,1652,823 size=700x335
2026-12-01 18:41:29 UTC  CROP  P06 P06_c01.jpg scan_box=426,1046,1013,1184 size=700x165
2026-12-01 18:41:30 UTC  CROP  P06 P06_c02.jpg scan_box=987,1038,1608,1168 size=700x147
2026-12-01 18:41:31 UTC  CROP  P07 P07_c01.jpg scan_box=1117,1166,1298,1288 size=700x472
2026-12-01 18:41:32 UTC  CROP  P08 P08_c01.jpg scan_box=797,1301,982,1387 size=700x325
2026-12-01 18:41:33 UTC  CROP  P09 P09_c01.jpg scan_box=270,1437,600,1532 size=700x202
2026-12-01 18:41:33 UTC  CROP  P11 P11_c01.jpg scan_box=824,1745,971,1853 size=700x514
2026-12-01 18:41:34 UTC  CROP  P12 P12_c01.jpg scan_box=560,1881,732,2001 size=700x488
2026-12-01 18:41:34 UTC  CROP  P13 P13_c01.jpg scan_box=1094,1906,1193,1993 size=700x615
2026-12-01 18:41:35 UTC  CROP  P15 P15_c01.jpg scan_box=383,2260,467,2328 size=700x567
2026-12-01 18:41:35 UTC  CROP  P16 P16_c01.jpg scan_box=1420,2233,1538,2301 size=700x403
2026-12-01 18:41:36 UTC  CROP  P17 P17_c01.jpg scan_box=11,1330,267,1446 size=700x317
2026-12-01 18:42:12 UTC  CROP  P17 P17_c02.jpg scan_box=27,1293,264,1442 size=700x440 on=G02
2026-12-01 18:42:27 UTC  READINGS  places=13 letters=25 seen_sha256=655deb633ce7e594ff3e59fc449865ed2d7dcdaedaf1ef54d4506a5d67ebe8ff
2026-12-01 18:43:23 UTC  APPLY  places=13 changed=1 page_sha256=c59d982b7e659b78f00b36c604dce0615ce15ca8a4183258234b135bee2a00b7 answers_sha256=cfd41901ea9c6e6fd5610ca05643d0f4c45b8d66d8c13ff0733650d6e5e6fb1c unknown_commands=0
2026-12-01 18:43:23 UTC  DONE  all conditions hold
```
