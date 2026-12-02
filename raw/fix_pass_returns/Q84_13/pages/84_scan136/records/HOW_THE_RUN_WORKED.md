# How the run worked: Q84_13_84_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_13_84_136

Page: cote 84, scan 136. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:42 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-02 11:33:27 UTC  CROP  P01 P01_c01.jpg scan_box=250,45,422,135 size=700x366
2026-12-02 11:33:27 UTC  CROP  P01 P01_c02.jpg scan_box=153,239,358,319 size=700x273
2026-12-02 11:33:27 UTC  CROP  P02 P02_c01.jpg scan_box=665,55,753,126 size=700x565
2026-12-02 11:33:27 UTC  CROP  P03 P03_c01.jpg scan_box=991,166,1135,268 size=700x496
2026-12-02 11:33:28 UTC  CROP  P05 P05_c01.jpg scan_box=725,423,981,548 size=700x342
2026-12-02 11:33:28 UTC  CROP  P05 P05_c02.jpg scan_box=338,541,852,642 size=700x138
2026-12-02 11:33:28 UTC  CROP  P06 P06_c01.jpg scan_box=1138,611,1385,797 size=700x527
2026-12-02 11:33:28 UTC  CROP  P07 P07_c01.jpg scan_box=347,778,769,870 size=700x153 on=G03
2026-12-02 11:33:28 UTC  CROP  P08 P08_c01.jpg scan_box=1340,722,1724,952 size=700x419
2026-12-02 11:33:28 UTC  CROP  P09 P09_c01.jpg scan_box=1378,951,1626,1037 size=700x243
2026-12-02 11:33:29 UTC  CROP  P10 P10_c01.jpg scan_box=1194,1028,1425,1114 size=700x261
2026-12-02 11:33:29 UTC  CROP  P11 P11_c01.jpg scan_box=1083,1190,1383,1326 size=700x317
2026-12-02 11:33:29 UTC  CROP  P12 P12_c01.jpg scan_box=171,1397,585,1480 size=700x140
2026-12-02 11:33:29 UTC  CROP  P12 P12_c02.jpg scan_box=799,1459,1156,1599 size=700x275
2026-12-02 11:33:29 UTC  CROP  P13 P13_c01.jpg scan_box=20,1601,112,1674 size=700x555
2026-12-02 11:34:16 UTC  CROP  P05 P05_c03.jpg scan_box=981,410,1654,536 size=700x131
2026-12-02 11:34:16 UTC  CROP  P12 P12_c03.jpg scan_box=582,1392,809,1464 size=700x222
2026-12-02 11:34:17 UTC  CROP  P10 P10_c02.jpg scan_box=323,1037,500,1133 size=700x380
2026-12-02 11:34:17 UTC  CROP  P01 P01_c03.jpg scan_box=95,146,310,246 size=700x326
2026-12-02 11:34:17 UTC  CROP  P08 P08_c02.jpg scan_box=847,788,1264,901 size=700x190
2026-12-02 11:34:17 UTC  CROP  P06 P06_c02.jpg scan_box=1561,604,1843,724 size=700x298
2026-12-02 11:35:08 UTC  READINGS  places=12 letters=23 seen_sha256=48e5987e0c9a68059ca7ccfa5c582fa2586659214b85545d65259936ba53a7b9
2026-12-02 11:36:53 UTC  CROP  P05 P05_c04.jpg scan_box=2012,376,2220,577 size=700x676 on=page.jpg
2026-12-02 11:36:54 UTC  CROP  P11 P11_c02.jpg scan_box=80,1341,672,1406 size=700x77 on=page.jpg
2026-12-02 11:36:54 UTC  CROP  P13 P13_c02.jpg scan_box=1100,1169,1392,1302 size=700x319 on=page.jpg
2026-12-02 11:40:01 UTC  APPLY  places=12 changed=8 page_sha256=8b94b2b2ea3b209a6c476b9e15fe9bfc975d085c029d8c0122508cd0e497900d answers_sha256=24a65fe21c67728c8d467398e7fb0d887cfc1dc9b243d68abdb1c961477ba5be unknown_commands=0
2026-12-02 11:40:01 UTC  DONE  all conditions hold
2026-12-02 12:16:24 UTC  DONE  all conditions hold
```
