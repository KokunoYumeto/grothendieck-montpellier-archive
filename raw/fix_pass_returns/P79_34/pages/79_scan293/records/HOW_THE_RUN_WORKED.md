# How the run worked: P79_34_79_293

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_34_79_293

Page: cote 79, scan 293. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:36:23 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=18
2026-12-01 18:37:50 UTC  CROP  P08 P08_c01.jpg scan_box=453,497,669,606 size=700x353
2026-12-01 18:37:50 UTC  CROP  P08 P08_c02.jpg scan_box=771,489,974,603 size=700x393
2026-12-01 18:37:51 UTC  CROP  P09 P09_c01.jpg scan_box=570,630,961,727 size=700x174
2026-12-01 18:37:51 UTC  CROP  P12 P12_c01.jpg scan_box=499,820,790,944 size=700x298
2026-12-01 18:37:51 UTC  CROP  P13 P13_c01.jpg scan_box=507,1050,772,1203 size=700x404
2026-12-01 18:37:52 UTC  CROP  P14 P14_c01.jpg scan_box=1062,1014,1266,1115 size=700x347
2026-12-01 18:37:53 UTC  CROP  P15 P15_c01.jpg scan_box=436,1303,686,1385 size=700x230
2026-12-01 18:37:54 UTC  CROP  P16 P16_c01.jpg scan_box=907,1261,1111,1387 size=700x432
2026-12-01 18:37:55 UTC  CROP  P17 P17_c01.jpg scan_box=139,1465,422,1629 size=700x406 on=page.jpg
2026-12-01 18:37:56 UTC  CROP  P19 P19_c01.jpg scan_box=346,1541,434,1593 size=700x414 on=page.jpg
2026-12-01 18:37:57 UTC  CROP  P20 P20_c01.jpg scan_box=502,1541,594,1597 size=700x426 on=page.jpg
2026-12-01 18:37:58 UTC  CROP  P21 P21_c01.jpg scan_box=715,1542,894,1641 size=700x387 on=G03
2026-12-01 18:37:59 UTC  CROP  P22 P22_c01.jpg scan_box=1183,1347,1377,1478 size=700x473 on=G04
2026-12-01 18:37:59 UTC  CROP  P23 P23_c01.jpg scan_box=377,1694,677,1914 size=700x513
2026-12-01 18:38:00 UTC  CROP  P23 P23_c02.jpg scan_box=770,1679,1161,1920 size=700x431
2026-12-01 18:38:01 UTC  CROP  P24 P24_c01.jpg scan_box=896,1972,1209,2124 size=700x340
2026-12-01 18:38:02 UTC  CROP  P25 P25_c01.jpg scan_box=1589,2072,1647,2122 size=700x603
2026-12-01 18:38:58 UTC  READINGS  places=15 letters=29 seen_sha256=9128ae35753185bc40c0deb5a683c74d3529d7b0424be39552b79a1f9b008b8b
2026-12-01 18:39:38 UTC  CROP  P22 P22_c02.jpg scan_box=1136,1440,1238,1513 size=700x501 on=G03
2026-12-01 18:39:39 UTC  CROP  P16 P16_c02.jpg scan_box=927,1396,1062,1530 size=700x695
2026-12-01 18:39:39 UTC  CROP  P24 P24_c02.jpg scan_box=477,2010,611,2176 size=565x700
2026-12-01 18:39:40 UTC  CROP  P08 P08_c03.jpg scan_box=462,65,817,155 size=700x177 on=G01
2026-12-01 18:41:22 UTC  APPLY  places=15 changed=3 page_sha256=5ed83de007dba30b4a3e2d3d12fb54e8dc896560e200339c97061302389a22bc answers_sha256=f96772141db9324ecc5053ef5173589d8b3f817d0c1f1752ac90b02218a63b7e unknown_commands=0
2026-12-01 18:41:22 UTC  DONE  all conditions hold
```
