# How the run worked: Q33_05_33_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_05_33_080

Page: cote 33, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:34 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=22
2026-12-02 12:50:13 UTC  CROP  P01 P01_c01.jpg scan_box=362,102,449,180 size=700x628
2026-12-02 12:50:13 UTC  CROP  P02 P02_c01.jpg scan_box=641,63,1404,180 size=700x107
2026-12-02 12:50:13 UTC  CROP  P03 P03_c01.jpg scan_box=1250,270,1590,367 size=700x200
2026-12-02 12:50:13 UTC  CROP  P04 P04_c01.jpg scan_box=236,399,600,480 size=700x156
2026-12-02 12:50:14 UTC  CROP  P05 P05_c01.jpg scan_box=223,544,326,638 size=700x639
2026-12-02 12:50:14 UTC  CROP  P06 P06_c01.jpg scan_box=336,539,561,654 size=700x358
2026-12-02 12:50:14 UTC  CROP  P08 P08_c01.jpg scan_box=459,867,642,965 size=700x375
2026-12-02 12:50:14 UTC  CROP  P09 P09_c01.jpg scan_box=662,869,765,997 size=563x700
2026-12-02 12:50:14 UTC  CROP  P11 P11_c01.jpg scan_box=236,1018,322,1141 size=489x700
2026-12-02 12:50:15 UTC  CROP  P13 P13_c01.jpg scan_box=987,1004,1059,1081 size=655x700
2026-12-02 12:50:15 UTC  CROP  P15 P15_c01.jpg scan_box=702,1254,832,1332 size=700x420
2026-12-02 12:50:15 UTC  CROP  P17 P17_c01.jpg scan_box=449,1433,847,1532 size=700x174
2026-12-02 12:50:15 UTC  CROP  P18 P18_c01.jpg scan_box=1022,1440,1269,1534 size=700x266
2026-12-02 12:50:15 UTC  CROP  P19 P19_c01.jpg scan_box=713,1535,960,1717 size=700x516
2026-12-02 12:50:16 UTC  CROP  P19 P19_c02.jpg scan_box=754,1723,1178,1843 size=700x198
2026-12-02 12:50:16 UTC  CROP  P20 P20_c01.jpg scan_box=913,1867,1080,1979 size=700x469
2026-12-02 12:50:16 UTC  CROP  P21 P21_c01.jpg scan_box=1455,1846,1660,1950 size=700x355
2026-12-02 12:50:16 UTC  CROP  P22 P22_c01.jpg scan_box=1297,1956,1660,2101 size=700x280
2026-12-02 12:50:17 UTC  CROP  P23 P23_c01.jpg scan_box=1331,1685,1656,1849 size=700x353 on=G04
2026-12-02 12:51:52 UTC  READINGS  places=20 letters=38 seen_sha256=383f2514dbfd3334ecbda5a6fe1e4fb5cf4c06e1d2e8b86d42671c593f2d1e4d
2026-12-02 12:53:05 UTC  CROP  P01 P01_c02.jpg scan_box=858,1028,921,1093 size=678x700 on=G02
2026-12-02 12:53:05 UTC  CROP  P18 P18_c02.jpg scan_box=702,1462,828,1526 size=700x356
2026-12-02 12:53:05 UTC  CROP  P19 P19_c03.jpg scan_box=649,1640,788,1703 size=700x317
2026-12-02 12:56:33 UTC  APPLY  places=20 changed=10 page_sha256=f97e80df842156ca6c269e573773282314f706363d0e8039e718a5f59bec663a answers_sha256=0e01d35235aebcb35056b3d6cb62604243a4ef13809074ee2e3610546d93927d unknown_commands=0
2026-12-02 12:56:34 UTC  DONE  all conditions hold
2026-12-02 13:05:29 UTC  DONE  all conditions hold
```
