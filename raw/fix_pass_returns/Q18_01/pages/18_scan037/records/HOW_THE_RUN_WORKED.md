# How the run worked: Q18_01_18_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_01_18_037

Page: cote 18, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 31 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |
| kept, without a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:38 UTC  PLACES  places=36 pictures=4 his=0 placed_by_map=47
2026-12-02 08:46:50 UTC  CROP  P01 P01_c01.jpg scan_box=294,185,359,257 size=632x700
2026-12-02 08:46:51 UTC  CROP  P02 P02_c01.jpg scan_box=346,187,431,253 size=700x544
2026-12-02 08:46:51 UTC  CROP  P06 P06_c01.jpg scan_box=733,330,843,413 size=700x528
2026-12-02 08:46:51 UTC  CROP  P10 P10_c01.jpg scan_box=812,478,985,543 size=700x263
2026-12-02 08:46:51 UTC  CROP  P11 P11_c01.jpg scan_box=643,553,732,647 size=663x700
2026-12-02 08:46:51 UTC  CROP  P11 P11_c02.jpg scan_box=1188,547,1289,637 size=700x624
2026-12-02 08:46:52 UTC  CROP  P13 P13_c01.jpg scan_box=205,744,801,851 size=700x126
2026-12-02 08:46:52 UTC  CROP  P16 P16_c01.jpg scan_box=927,817,1283,896 size=700x155
2026-12-02 08:46:52 UTC  CROP  P21 P21_c01.jpg scan_box=738,1098,881,1177 size=700x387
2026-12-02 08:46:52 UTC  CROP  P22 P22_c01.jpg scan_box=845,1213,931,1307 size=640x700
2026-12-02 08:46:52 UTC  CROP  P23 P23_c01.jpg scan_box=1267,1201,1413,1256 size=700x264
2026-12-02 08:46:52 UTC  CROP  P27 P27_c01.jpg scan_box=736,1370,886,1462 size=700x429
2026-12-02 08:46:53 UTC  CROP  P30 P30_c01.jpg scan_box=1398,1430,1664,1499 size=700x182
2026-12-02 08:46:53 UTC  CROP  P31 P31_c01.jpg scan_box=619,1545,843,1624 size=700x247
2026-12-02 08:46:53 UTC  CROP  P37 P37_c01.jpg scan_box=857,1782,945,1866 size=700x668
2026-12-02 08:46:53 UTC  CROP  P39 P39_c01.jpg scan_box=1366,1768,1570,1831 size=700x216
2026-12-02 08:46:53 UTC  CROP  P40 P40_c01.jpg scan_box=841,1855,916,1932 size=682x700
2026-12-02 08:46:53 UTC  CROP  P42 P42_c01.jpg scan_box=782,1911,1068,2002 size=700x223
2026-12-02 08:46:54 UTC  CROP  P43 P43_c01.jpg scan_box=735,2015,984,2104 size=700x250
2026-12-02 08:46:54 UTC  CROP  P44 P44_c01.jpg scan_box=1170,2014,1341,2072 size=700x237
2026-12-02 08:46:54 UTC  CROP  P45 P45_c01.jpg scan_box=1384,2079,1474,2128 size=700x381
2026-12-02 08:46:54 UTC  CROP  P46 P46_c01.jpg scan_box=1161,2102,1276,2132 size=700x183
2026-12-02 08:46:54 UTC  CROP  P47 P47_c01.jpg scan_box=1365,2091,1659,2135 size=700x105
2026-12-02 08:46:54 UTC  CROP  P48 P48_c01.jpg scan_box=15,2062,114,2142 size=700x566
2026-12-02 08:47:38 UTC  READINGS  places=36 letters=71 seen_sha256=2d79348bf1c27c93e6b2e313448d2aef131228fb3deb3760e3fd0a276242e80f
2026-12-02 08:54:59 UTC  CROP  P12 P12_c01.jpg scan_box=211,663,464,749 size=700x238
2026-12-02 08:54:59 UTC  CROP  P17 P17_c01.jpg scan_box=580,971,714,1027 size=700x293
2026-12-02 08:54:59 UTC  CROP  P21 P21_c02.jpg scan_box=1098,1070,1251,1166 size=700x439
2026-12-02 08:54:59 UTC  CROP  P27 P27_c02.jpg scan_box=897,1366,1235,1456 size=700x186
2026-12-02 08:54:59 UTC  CROP  P48 P48_c02.jpg scan_box=1032,2016,1659,2134 size=700x132 on=G04
2026-12-02 08:55:00 UTC  CROP  P02 P02_c02.jpg scan_box=400,201,539,256 size=700x277
2026-12-02 08:55:00 UTC  CROP  X01 X01_c01.jpg scan_box=309,1305,448,1395 size=700x453 on=G03
2026-12-02 08:55:00 UTC  CROP  P34 P34_c01.jpg scan_box=461,1705,1174,1781 size=700x75
2026-12-02 08:55:00 UTC  CROP  P36 P36_c01.jpg scan_box=1498,1693,1652,1753 size=700x273
2026-12-02 09:08:28 UTC  APPLY  places=36 changed=10 page_sha256=16e911254ec9afc669989cb66972d57af2ce14cc4aa78c04b2b1be62d20ec353 answers_sha256=6a42c27a8891134b22e98f83f8bdb7d9909775557fe59fb80595681f236fafb1 unknown_commands=0
2026-12-02 09:08:28 UTC  DONE  all conditions hold
2026-12-02 09:39:21 UTC  DONE  all conditions hold
```
