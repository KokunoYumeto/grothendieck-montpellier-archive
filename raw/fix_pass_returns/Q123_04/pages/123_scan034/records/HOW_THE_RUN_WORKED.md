# How the run worked: Q123_04_123_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_04_123_034

Page: cote 123, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 12:00:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 8 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 19 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:48:16 UTC  PLACES  places=33 pictures=5 his=3 placed_by_map=50
2026-12-03 11:50:49 UTC  CROP  P01 P01_c01.jpg scan_box=339,121,579,216 size=700x277
2026-12-03 11:50:49 UTC  CROP  P02 P02_c01.jpg scan_box=1112,98,1175,176 size=565x700
2026-12-03 11:50:49 UTC  CROP  P03 P03_c01.jpg scan_box=1162,138,1213,182 size=700x604
2026-12-03 11:50:49 UTC  CROP  P05 P05_c01.jpg scan_box=1509,115,1610,190 size=700x520
2026-12-03 11:50:49 UTC  CROP  P07 P07_c01.jpg scan_box=823,297,904,365 size=700x588
2026-12-03 11:50:49 UTC  CROP  P10 P10_c01.jpg scan_box=335,427,451,509 size=700x495
2026-12-03 11:50:49 UTC  CROP  P13 P13_c01.jpg scan_box=889,423,1052,478 size=700x236
2026-12-03 11:50:50 UTC  CROP  P16 P16_c01.jpg scan_box=608,488,704,567 size=700x576
2026-12-03 11:50:50 UTC  CROP  P17 P17_c01.jpg scan_box=1222,480,1384,537 size=700x246
2026-12-03 11:50:50 UTC  CROP  P19 P19_c01.jpg scan_box=342,569,434,635 size=700x502
2026-12-03 11:50:50 UTC  CROP  P22 P22_c01.jpg scan_box=965,586,1432,664 size=700x117
2026-12-03 11:50:50 UTC  CROP  P24 P24_c01.jpg scan_box=872,664,923,720 size=638x700
2026-12-03 11:50:50 UTC  CROP  P28 P28_c01.jpg scan_box=1564,784,1649,851 size=700x552
2026-12-03 11:50:50 UTC  CROP  P30 P30_c01.jpg scan_box=771,1018,861,1085 size=700x521
2026-12-03 11:50:51 UTC  CROP  P32 P32_c01.jpg scan_box=1455,1082,1545,1156 size=700x576
2026-12-03 11:50:51 UTC  CROP  P33 P33_c01.jpg scan_box=339,1265,524,1398 size=700x503
2026-12-03 11:50:51 UTC  CROP  P34 P34_c01.jpg scan_box=878,1257,986,1328 size=700x460
2026-12-03 11:50:51 UTC  CROP  P35 P35_c01.jpg scan_box=639,1376,719,1471 size=589x700
2026-12-03 11:50:51 UTC  CROP  P37 P37_c01.jpg scan_box=1374,1285,1643,1366 size=700x211
2026-12-03 11:50:51 UTC  CROP  P38 P38_c01.jpg scan_box=1031,1384,1461,1485 size=700x164
2026-12-03 11:50:51 UTC  CROP  P39 P39_c01.jpg scan_box=878,1511,945,1584 size=642x700 on=G04
2026-12-03 11:50:52 UTC  CROP  P40 P40_c01.jpg scan_box=961,1485,1247,1563 size=700x191 on=G04
2026-12-03 11:50:52 UTC  CROP  P43 P43_c01.jpg scan_box=1157,1692,1230,1748 size=700x537
2026-12-03 11:50:52 UTC  CROP  P44 P44_c01.jpg scan_box=1573,1748,1642,1826 size=619x700
2026-12-03 11:50:52 UTC  CROP  P45 P45_c01.jpg scan_box=764,1874,866,1989 size=621x700
2026-12-03 11:50:52 UTC  CROP  P46 P46_c01.jpg scan_box=1317,1830,1400,1900 size=700x590
2026-12-03 11:50:52 UTC  CROP  P47 P47_c01.jpg scan_box=1445,1834,1495,1903 size=507x700
2026-12-03 11:50:52 UTC  CROP  P48 P48_c01.jpg scan_box=608,2009,735,2065 size=700x309
2026-12-03 11:50:53 UTC  CROP  P49 P49_c01.jpg scan_box=1209,1936,1405,2007 size=700x254
2026-12-03 11:50:53 UTC  CROP  P51 P51_c01.jpg scan_box=20,1147,320,1437 size=700x677
2026-12-03 11:50:53 UTC  CROP  P51 P51_c02.jpg scan_box=23,1837,318,2091 size=700x603
2026-12-03 11:51:51 UTC  CROP  P39 P39_c02.jpg scan_box=868,1473,951,1565 size=632x700 on=G04
2026-12-03 11:51:51 UTC  CROP  P51 P51_c03.jpg scan_box=20,1402,337,1768 size=606x700
2026-12-03 11:51:51 UTC  CROP  P50 P50_c01.jpg scan_box=1545,2036,1621,2105 size=700x636
2026-12-03 11:54:02 UTC  READINGS  places=33 letters=65 seen_sha256=32488dba909d3c424bcdf569bf4e8b3193b0a0698a1314028583cf10dfd1e71b
2026-12-03 11:55:25 UTC  CROP  P22 P22_c02.jpg scan_box=1412,577,1649,656 size=700x233
2026-12-03 11:56:27 UTC  CROP  X01 X01_c01.jpg scan_box=525,2006,587,2064 size=700x655 on=G04
2026-12-03 12:00:43 UTC  APPLY  places=33 changed=13 page_sha256=ea0acdfa19d245699241330dde323224712f06c8a75ed380518089a051b03ed3 answers_sha256=cda6dc07a3b7833e784bc8c6ce3e53ff885669b85b880d5061170b3ad30c7c3b unknown_commands=0
2026-12-03 12:00:43 UTC  DONE  all conditions hold
```
