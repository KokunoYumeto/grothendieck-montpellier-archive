# How the run worked: Q127_01_127_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_01_127_003

Page: cote 127, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 6 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 21 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:10 UTC  PLACES  places=31 pictures=7 his=0 placed_by_map=40
2026-12-02 08:17:57 UTC  CROP  P02 P02_c01.jpg scan_box=665,181,806,243 size=700x308
2026-12-02 08:17:57 UTC  CROP  P03 P03_c01.jpg scan_box=830,129,1114,260 size=700x323
2026-12-02 08:17:57 UTC  CROP  P05 P05_c01.jpg scan_box=1044,358,1218,456 size=700x394
2026-12-02 08:17:58 UTC  CROP  P08 P08_c01.jpg scan_box=300,516,361,550 size=700x390
2026-12-02 08:17:58 UTC  CROP  P09 P09_c01.jpg scan_box=1053,485,1154,568 size=700x575
2026-12-02 08:17:58 UTC  CROP  P10 P10_c01.jpg scan_box=147,612,195,666 size=622x700
2026-12-02 08:17:58 UTC  CROP  P11 P11_c01.jpg scan_box=266,560,363,626 size=700x476
2026-12-02 08:17:58 UTC  CROP  P12 P12_c01.jpg scan_box=861,545,978,604 size=700x353
2026-12-02 08:17:58 UTC  CROP  P14 P14_c01.jpg scan_box=290,689,593,776 size=700x201
2026-12-02 08:17:59 UTC  CROP  P15 P15_c01.jpg scan_box=216,784,655,867 size=700x132
2026-12-02 08:17:59 UTC  CROP  P19 P19_c01.jpg scan_box=730,1109,1098,1171 size=700x118 on=G04
2026-12-02 08:17:59 UTC  CROP  P20 P20_c01.jpg scan_box=336,1258,687,1310 size=700x104
2026-12-02 08:17:59 UTC  CROP  P22 P22_c01.jpg scan_box=211,1361,357,1411 size=700x240
2026-12-02 08:17:59 UTC  CROP  P23 P23_c01.jpg scan_box=380,1360,534,1405 size=700x205
2026-12-02 08:17:59 UTC  CROP  P24 P24_c01.jpg scan_box=699,1279,1638,1357 size=700x58
2026-12-02 08:18:35 UTC  CROP  P24 P24_c02.jpg scan_box=1387,1272,1636,1349 size=700x216
2026-12-02 08:18:35 UTC  CROP  P25 P25_c01.jpg scan_box=1167,1325,1541,1408 size=700x155
2026-12-02 08:18:35 UTC  CROP  P26 P26_c01.jpg scan_box=215,1521,561,1592 size=700x144
2026-12-02 08:18:35 UTC  CROP  P28 P28_c01.jpg scan_box=1461,1502,1508,1551 size=671x700
2026-12-02 08:18:36 UTC  CROP  P29 P29_c01.jpg scan_box=1375,1577,1469,1641 size=700x477
2026-12-02 08:18:36 UTC  CROP  P30 P30_c01.jpg scan_box=1391,1643,1551,1701 size=700x254
2026-12-02 08:18:36 UTC  CROP  P31 P31_c01.jpg scan_box=1113,1692,1371,1766 size=700x201
2026-12-02 08:18:36 UTC  CROP  P33 P33_c01.jpg scan_box=933,1736,1385,1806 size=700x108
2026-12-02 08:18:36 UTC  CROP  P33 P33_c02.jpg scan_box=1373,1730,1657,1795 size=700x160
2026-12-02 08:18:36 UTC  CROP  P34 P34_c01.jpg scan_box=1163,1786,1319,1836 size=700x224 on=G06
2026-12-02 08:18:37 UTC  CROP  P35 P35_c01.jpg scan_box=415,1951,489,2006 size=700x520
2026-12-02 08:18:37 UTC  CROP  P37 P37_c01.jpg scan_box=1017,1924,1074,1974 size=700x614
2026-12-02 08:18:37 UTC  CROP  P38 P38_c01.jpg scan_box=688,1838,885,1903 size=700x231
2026-12-02 08:18:37 UTC  CROP  P41 P41_c01.jpg scan_box=1225,49,1541,198 size=700x330 on=page.jpg
2026-12-02 08:18:37 UTC  CROP  P42 P42_c01.jpg scan_box=11,749,213,1408 size=215x700 on=page.jpg
2026-12-02 08:18:37 UTC  CROP  P43 P43_c01.jpg scan_box=11,1933,221,2139 size=700x687 on=page.jpg
2026-12-02 08:18:37 UTC  CROP  P44 P44_c01.jpg scan_box=19,1944,274,2120 size=700x483 on=page.jpg
2026-12-02 08:18:38 UTC  CROP  P46 P46_c01.jpg scan_box=34,1978,289,2139 size=700x442 on=page.jpg
2026-12-02 08:20:18 UTC  READINGS  places=31 letters=62 seen_sha256=b317dd681ed5c9d14eac12f10aaa7611ad664c5d14f75e200bbb4fea85551a64
2026-12-02 08:21:31 UTC  CROP  P43 P43_c02.jpg scan_box=1255,49,1526,198 size=700x385 on=page.jpg
2026-12-02 08:21:32 UTC  CROP  P44 P44_c02.jpg scan_box=0,646,266,1465 size=227x700 on=page.jpg
2026-12-02 08:21:32 UTC  CROP  P46 P46_c02.jpg scan_box=0,1853,316,2146 size=700x649 on=page.jpg
2026-12-02 08:22:46 UTC  CROP  X01 X01_c01.jpg scan_box=366,868,573,949 size=700x274 on=G03
2026-12-02 08:30:25 UTC  APPLY  places=31 changed=8 page_sha256=63c794d499e5d74030a383c25d98f1e5a972e24638ae2c627da70ebac818b9cf answers_sha256=da9282dd1233b159a91b3e4ae812169557a01d77f18cb3c96947eacd601641ca unknown_commands=0
2026-12-02 08:30:25 UTC  DONE  all conditions hold
2026-12-02 09:07:49 UTC  DONE  all conditions hold
```
