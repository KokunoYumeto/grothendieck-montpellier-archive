# How the run worked: P78_02_78_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_02_78_008

Page: cote 78, scan 8. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:35:53 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=13
2026-12-01 18:36:40 UTC  CROP  P01 P01_c01.jpg scan_box=422,51,538,133 size=700x495
2026-12-01 18:36:40 UTC  CROP  P03 P03_c01.jpg scan_box=693,260,789,329 size=700x503
2026-12-01 18:36:42 UTC  CROP  P04 P04_c01.jpg scan_box=515,495,1426,592 size=700x75
2026-12-01 18:36:44 UTC  CROP  P05 P05_c01.jpg scan_box=966,811,1089,895 size=700x478
2026-12-01 18:36:45 UTC  CROP  P06 P06_c01.jpg scan_box=724,904,923,996 size=700x324
2026-12-01 18:36:46 UTC  CROP  P07 P07_c01.jpg scan_box=678,1011,1022,1113 size=700x208
2026-12-01 18:36:48 UTC  CROP  P08 P08_c01.jpg scan_box=567,1216,1028,1346 size=700x197
2026-12-01 18:36:50 UTC  CROP  P09 P09_c01.jpg scan_box=1199,1227,1297,1323 size=700x686
2026-12-01 18:36:52 UTC  CROP  P11 P11_c01.jpg scan_box=647,1658,894,1749 size=700x258
2026-12-01 18:36:53 UTC  CROP  P11 P11_c02.jpg scan_box=898,1655,1292,1740 size=700x151
2026-12-01 18:36:55 UTC  CROP  P12 P12_c01.jpg scan_box=157,1812,252,1892 size=700x589
2026-12-01 18:36:57 UTC  CROP  P13 P13_c01.jpg scan_box=233,1918,329,1981 size=700x459
2026-12-01 18:36:59 UTC  CROP  P14 P14_c01.jpg scan_box=381,1911,469,1981 size=700x557
2026-12-01 18:37:00 UTC  CROP  P15 P15_c01.jpg scan_box=468,1802,558,1880 size=700x607
2026-12-01 18:37:02 UTC  CROP  P17 P17_c01.jpg scan_box=697,2068,920,2233 size=700x518
2026-12-01 18:37:03 UTC  CROP  P17 P17_c02.jpg scan_box=941,2059,1079,2224 size=585x700
2026-12-01 18:37:04 UTC  CROP  P17 P17_c03.jpg scan_box=1148,2061,1316,2224 size=700x679
2026-12-01 18:37:54 UTC  READINGS  places=14 letters=26 seen_sha256=b65755952df093b016805b0a50ed05e2a8c334f91cbaa0ae18c15fe9f51fa7bd
2026-12-01 18:39:04 UTC  APPLY  places=14 changed=6 page_sha256=ecc6a79ad2fa38745bbd13f18e842b6339df213c507fcbf5bc34f173736c967b answers_sha256=311e6b18547d417fea8ec183f3901766f962af1cf17ca586a853b41dd99103c3 unknown_commands=0
2026-12-01 18:39:05 UTC  DONE  all conditions hold
```
