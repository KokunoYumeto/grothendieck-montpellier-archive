# How the run worked: Q62_02_62_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_02_62_061

Page: cote 62, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:32 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=30
2026-12-02 09:09:32 UTC  CROP  P01 P01_c01.jpg scan_box=696,35,817,161 size=672x700
2026-12-02 09:09:32 UTC  CROP  P02 P02_c01.jpg scan_box=1054,229,1159,310 size=700x540
2026-12-02 09:09:32 UTC  CROP  P03 P03_c01.jpg scan_box=150,287,347,362 size=700x266
2026-12-02 09:09:32 UTC  CROP  P04 P04_c01.jpg scan_box=199,357,641,451 size=700x149
2026-12-02 09:09:32 UTC  CROP  P05 P05_c01.jpg scan_box=772,406,857,461 size=700x453
2026-12-02 09:09:32 UTC  CROP  P06 P06_c01.jpg scan_box=1168,422,1271,475 size=700x360
2026-12-02 09:09:33 UTC  CROP  P07 P07_c01.jpg scan_box=363,453,425,513 size=700x677
2026-12-02 09:09:33 UTC  CROP  P08 P08_c01.jpg scan_box=575,706,681,776 size=700x462
2026-12-02 09:09:33 UTC  CROP  P09 P09_c01.jpg scan_box=358,770,462,842 size=700x485
2026-12-02 09:09:33 UTC  CROP  P10 P10_c01.jpg scan_box=1299,834,1403,907 size=700x491
2026-12-02 09:09:33 UTC  CROP  P12 P12_c01.jpg scan_box=1060,995,1324,1061 size=700x175
2026-12-02 09:09:33 UTC  CROP  P14 P14_c01.jpg scan_box=358,1121,447,1172 size=700x401
2026-12-02 09:09:34 UTC  CROP  P16 P16_c01.jpg scan_box=801,1213,948,1286 size=700x348
2026-12-02 09:09:34 UTC  CROP  P17 P17_c01.jpg scan_box=381,1277,473,1354 size=700x586
2026-12-02 09:09:34 UTC  CROP  P18 P18_c01.jpg scan_box=1269,1357,1351,1410 size=700x452
2026-12-02 09:09:34 UTC  CROP  P19 P19_c01.jpg scan_box=623,1415,907,1491 size=700x187
2026-12-02 09:09:34 UTC  CROP  P20 P20_c01.jpg scan_box=1163,1434,1231,1489 size=700x566
2026-12-02 09:09:34 UTC  CROP  P21 P21_c01.jpg scan_box=1125,1596,1197,1646 size=700x486
2026-12-02 09:09:35 UTC  CROP  P22 P22_c01.jpg scan_box=1459,1612,1629,1685 size=700x301
2026-12-02 09:09:35 UTC  CROP  P23 P23_c01.jpg scan_box=294,1622,391,1669 size=700x339
2026-12-02 09:09:35 UTC  CROP  P24 P24_c01.jpg scan_box=341,1711,430,1786 size=700x590
2026-12-02 09:09:35 UTC  CROP  P25 P25_c01.jpg scan_box=1269,1745,1372,1818 size=700x496
2026-12-02 09:09:35 UTC  CROP  P26 P26_c01.jpg scan_box=1456,1844,1555,1913 size=700x488
2026-12-02 09:09:35 UTC  CROP  P27 P27_c01.jpg scan_box=383,1961,464,2027 size=700x570
2026-12-02 09:09:36 UTC  CROP  P28 P28_c01.jpg scan_box=537,1971,649,2032 size=700x381
2026-12-02 09:09:36 UTC  CROP  P29 P29_c01.jpg scan_box=1424,1991,1510,2038 size=700x383
2026-12-02 09:09:36 UTC  CROP  P30 P30_c01.jpg scan_box=341,2042,479,2100 size=700x294
2026-12-02 09:10:22 UTC  CROP  P01 P01_c02.jpg scan_box=138,189,174,232 size=586x700
2026-12-02 09:10:22 UTC  CROP  P15 P15_c01.jpg scan_box=506,1196,568,1269 size=595x700
2026-12-02 09:10:22 UTC  CROP  P11 P11_c01.jpg scan_box=1166,923,1419,1004 size=700x224
2026-12-02 09:11:33 UTC  READINGS  places=29 letters=58 seen_sha256=ff5df1c7c0696d654998a5e935d10c89df892cb4ec291df89cc5ed7a7768e01d
2026-12-02 09:13:07 UTC  CROP  P01 P01_c03.jpg scan_box=1268,167,1413,260 size=700x449
2026-12-02 09:15:47 UTC  APPLY  places=29 changed=7 page_sha256=1bd9414d3cfaa13ec4185165229c4c53f9235dfd6fb2107f886edf4687396db7 answers_sha256=f43fb23cee61459c45ae5af6abbb68bdd9cdc23c4c686f6dfbd26dcf44c33232 unknown_commands=0
2026-12-02 09:15:47 UTC  DONE  all conditions hold
2026-12-02 09:45:34 UTC  READINGS  places=29 letters=58 seen_sha256=b74a5bb25cf9b52ea16f955a98d2578ecc5828e76955c760c1285e2d6835a5ca
2026-12-02 09:45:34 UTC  APPLY  places=29 changed=7 page_sha256=1bd9414d3cfaa13ec4185165229c4c53f9235dfd6fb2107f886edf4687396db7 answers_sha256=f43fb23cee61459c45ae5af6abbb68bdd9cdc23c4c686f6dfbd26dcf44c33232 unknown_commands=0
2026-12-02 09:45:35 UTC  DONE  all conditions hold
2026-12-02 09:46:37 UTC  DONE  all conditions hold
```
