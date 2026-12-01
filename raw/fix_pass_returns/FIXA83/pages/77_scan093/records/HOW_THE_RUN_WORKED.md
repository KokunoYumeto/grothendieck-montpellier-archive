# How the run worked: FIXA83_77_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA83_77_093

Page: cote 77, scan 93. Written by tools/done.py from out/progress.log, 2026-12-01 10:50:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:45:13 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=0
2026-12-01 10:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=620,83,735,170 size=700x530
2026-12-01 10:46:50 UTC  CROP  P01 P01_c02.jpg scan_box=1154,88,1298,165 size=700x374
2026-12-01 10:46:50 UTC  CROP  P03 P03_c01.jpg scan_box=1252,448,1438,536 size=700x331
2026-12-01 10:46:51 UTC  CROP  P04 P04_c01.jpg scan_box=1242,584,1402,682 size=700x429
2026-12-01 10:46:52 UTC  CROP  P04 P04_c02.jpg scan_box=1448,589,1636,683 size=700x350
2026-12-01 10:46:53 UTC  CROP  P05 P05_c01.jpg scan_box=261,753,438,822 size=700x273
2026-12-01 10:46:53 UTC  CROP  P06 P06_c01.jpg scan_box=611,870,782,1029 size=700x651
2026-12-01 10:46:54 UTC  CROP  P07 P07_c01.jpg scan_box=813,928,944,1058 size=700x695
2026-12-01 10:46:55 UTC  CROP  P08 P08_c01.jpg scan_box=1001,979,1179,1079 size=700x393
2026-12-01 10:46:56 UTC  CROP  P09 P09_c01.jpg scan_box=632,1118,794,1226 size=700x467
2026-12-01 10:46:56 UTC  CROP  P09 P09_c02.jpg scan_box=1220,1098,1536,1216 size=700x261
2026-12-01 10:47:10 UTC  CROP  P10 P10_c01.jpg scan_box=569,1228,993,1335 size=700x177
2026-12-01 10:47:11 UTC  CROP  P11 P11_c01.jpg scan_box=1401,1203,1666,1313 size=700x291
2026-12-01 10:47:12 UTC  CROP  P12 P12_c01.jpg scan_box=731,1332,1207,1445 size=700x166
2026-12-01 10:47:12 UTC  CROP  P12 P12_c02.jpg scan_box=1199,1334,1511,1449 size=700x258
2026-12-01 10:47:13 UTC  CROP  P12 P12_c03.jpg scan_box=631,1421,1252,1520 size=700x112 on=G06
2026-12-01 10:47:13 UTC  CROP  P13 P13_c01.jpg scan_box=464,1525,560,1637 size=600x700
2026-12-01 10:47:14 UTC  CROP  P14 P14_c01.jpg scan_box=1068,1518,1271,1631 size=700x390
2026-12-01 10:47:14 UTC  CROP  P15 P15_c01.jpg scan_box=369,1681,670,1774 size=700x216
2026-12-01 10:47:15 UTC  CROP  P16 P16_c01.jpg scan_box=1313,1656,1540,1743 size=700x268
2026-12-01 10:47:15 UTC  CROP  P17 P17_c01.jpg scan_box=745,1743,1357,1875 size=700x151
2026-12-01 10:47:16 UTC  CROP  P18 P18_c01.jpg scan_box=816,1989,1141,2084 size=700x205
2026-12-01 10:47:16 UTC  CROP  P19 P19_c01.jpg scan_box=531,2111,875,2303 size=700x391 on=page.jpg
2026-12-01 10:47:17 UTC  CROP  P19 P19_c02.jpg scan_box=846,2099,1514,2315 size=700x226 on=page.jpg
2026-12-01 10:47:52 UTC  READINGS  places=19 letters=32 seen_sha256=ddaf34c93d088aa0f94c3789c430012a07ec4c661f4a5b739043a252a284f83f
2026-12-01 10:48:30 UTC  CROP  P04 P04_c03.jpg scan_box=1234,669,1500,771 size=700x268
2026-12-01 10:48:30 UTC  CROP  P06 P06_c02.jpg scan_box=420,837,792,954 size=700x220
2026-12-01 10:48:31 UTC  CROP  P12 P12_c04.jpg scan_box=270,1339,412,1442 size=700x508
2026-12-01 10:48:31 UTC  CROP  P12 P12_c05.jpg scan_box=754,1346,818,1424 size=574x700
2026-12-01 10:48:32 UTC  CROP  P17 P17_c02.jpg scan_box=584,1793,753,1877 size=700x348
2026-12-01 10:48:32 UTC  CROP  P18 P18_c02.jpg scan_box=210,2020,324,2093 size=700x448
2026-12-01 10:48:32 UTC  CROP  P18 P18_c03.jpg scan_box=914,1991,1005,2075 size=700x646
2026-12-01 10:48:33 UTC  CROP  P19 P19_c03.jpg scan_box=1202,2119,1518,2267 size=700x328 on=page.jpg
2026-12-01 10:48:45 UTC  CROP  P18 P18_c04.jpg scan_box=919,1938,1020,2069 size=540x700
2026-12-01 10:48:46 UTC  CROP  P02 P02_c01.jpg scan_box=266,302,394,382 size=700x438
2026-12-01 10:48:46 UTC  CROP  P01 P01_c03.jpg scan_box=235,79,336,176 size=700x672 on=page.jpg
2026-12-01 10:49:30 UTC  APPLY  places=19 changed=5 page_sha256=7b2cf66008519291df9b841bc323b0374e02b75ba607c055b91b3e3ada1346f6 answers_sha256=422aa403906f350376d3ed4cb0105af79ad9071a6ac2d33dc7fe115bb8020854 unknown_commands=0
2026-12-01 10:50:09 UTC  DONE  all conditions hold
```
