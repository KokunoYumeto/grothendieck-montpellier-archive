# How the run worked: Q9_20_9_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_20_9_016

Page: cote 9, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:20 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=37
2026-12-02 12:05:35 UTC  CROP  P04 P04_c01.jpg scan_box=942,211,1115,280 size=700x279
2026-12-02 12:05:36 UTC  CROP  P06 P06_c01.jpg scan_box=253,291,460,357 size=700x223
2026-12-02 12:05:36 UTC  CROP  P08 P08_c01.jpg scan_box=522,549,632,615 size=700x420
2026-12-02 12:05:36 UTC  CROP  P09 P09_c01.jpg scan_box=1214,527,1336,597 size=700x402
2026-12-02 12:05:36 UTC  CROP  P14 P14_c01.jpg scan_box=1182,694,1447,786 size=700x243
2026-12-02 12:05:37 UTC  CROP  P15 P15_c01.jpg scan_box=1172,816,1435,926 size=700x293
2026-12-02 12:05:37 UTC  CROP  P16 P16_c01.jpg scan_box=808,940,900,999 size=700x449
2026-12-02 12:05:37 UTC  CROP  P19 P19_c01.jpg scan_box=1336,1044,1501,1109 size=700x276
2026-12-02 12:05:37 UTC  CROP  P23 P23_c01.jpg scan_box=1356,1442,1665,1573 size=700x297
2026-12-02 12:05:38 UTC  CROP  P23 P23_c02.jpg scan_box=823,1567,1073,1660 size=700x260
2026-12-02 12:05:38 UTC  CROP  P24 P24_c01.jpg scan_box=358,1687,723,1760 size=700x140
2026-12-02 12:05:38 UTC  CROP  P27 P27_c01.jpg scan_box=1150,1794,1317,1870 size=700x319
2026-12-02 12:05:38 UTC  CROP  P28 P28_c01.jpg scan_box=538,1867,750,1933 size=700x218
2026-12-02 12:05:38 UTC  CROP  P33 P33_c01.jpg scan_box=1326,1952,1517,2026 size=700x271
2026-12-02 12:05:39 UTC  CROP  P35 P35_c01.jpg scan_box=864,2027,1069,2097 size=700x239
2026-12-02 12:05:39 UTC  CROP  P36 P36_c01.jpg scan_box=1074,1996,1370,2101 size=700x248
2026-12-02 12:05:39 UTC  CROP  P37 P37_c01.jpg scan_box=1355,2026,1600,2093 size=700x191
2026-12-02 12:05:39 UTC  CROP  P38 P38_c01.jpg scan_box=128,1354,708,1591 size=700x286 on=G04
2026-12-02 12:05:39 UTC  CROP  P38 P38_c02.jpg scan_box=195,1386,559,1589 size=700x390 on=G04
2026-12-02 12:05:40 UTC  CROP  P39 P39_c01.jpg scan_box=5,1587,706,1680 size=700x93 on=G04
2026-12-02 12:08:08 UTC  READINGS  places=19 letters=36 seen_sha256=515f3c06893379dca6b8d55b8159c9b36ba1c7c7296c2412d1a8e4039133b4f6
2026-12-02 12:13:14 UTC  CROP  P38 P38_c03.jpg scan_box=364,1584,693,1675 size=700x194 on=G04
2026-12-02 12:13:15 UTC  CROP  P39 P39_c02.jpg scan_box=805,1395,1590,1555 size=700x143 on=G04
2026-12-02 12:13:15 UTC  CROP  X01 X01_c01.jpg scan_box=825,1462,1338,1560 size=700x134 on=G04
2026-12-02 12:18:26 UTC  APPLY  places=19 changed=17 page_sha256=d159a40c38a52036abaa57f3b4c7b3fef4be0eecb9cc45e7160279ac953195d8 answers_sha256=ddf444278f04bed5eb58bf8a8bd2af5301058c4ba4775dee0ecbbf4824d77dbb unknown_commands=0
2026-12-02 12:18:26 UTC  DONE  all conditions hold
2026-12-02 12:25:23 UTC  DONE  all conditions hold
```
