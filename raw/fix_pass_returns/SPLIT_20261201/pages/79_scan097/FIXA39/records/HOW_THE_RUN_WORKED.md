# How the run worked: FIXA39_79_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA39_79_097

Page: cote 79, scan 97. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:17:24 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-01 15:17:42 UTC  CROP  P01 P01_c01.jpg scan_box=1127,221,1237,293 size=700x458
2026-12-01 15:17:42 UTC  CROP  P01 P01_c02.jpg scan_box=1238,247,1410,300 size=700x216
2026-12-01 15:17:42 UTC  CROP  P02 P02_c01.jpg scan_box=229,592,453,699 size=700x334
2026-12-01 15:17:42 UTC  CROP  P03 P03_c01.jpg scan_box=602,580,797,665 size=700x305
2026-12-01 15:17:42 UTC  CROP  P04 P04_c01.jpg scan_box=830,546,1060,640 size=700x286
2026-12-01 15:17:42 UTC  CROP  P05 P05_c01.jpg scan_box=1176,610,1356,721 size=700x432
2026-12-01 15:17:42 UTC  CROP  P06 P06_c01.jpg scan_box=1457,622,1612,718 size=700x434
2026-12-01 15:17:42 UTC  CROP  P07 P07_c01.jpg scan_box=1163,746,1291,840 size=700x514
2026-12-01 15:17:42 UTC  CROP  P08 P08_c01.jpg scan_box=858,892,938,967 size=700x656
2026-12-01 15:17:42 UTC  CROP  P09 P09_c01.jpg scan_box=696,1002,824,1099 size=700x530
2026-12-01 15:17:42 UTC  CROP  P10 P10_c01.jpg scan_box=519,1128,742,1222 size=700x295
2026-12-01 15:17:42 UTC  CROP  P11 P11_c01.jpg scan_box=502,1236,660,1344 size=700x478
2026-12-01 15:17:42 UTC  CROP  P11 P11_c02.jpg scan_box=859,1225,1177,1376 size=700x332
2026-12-01 15:17:42 UTC  CROP  P11 P11_c03.jpg scan_box=796,1367,962,1464 size=700x409
2026-12-01 15:17:42 UTC  CROP  P12 P12_c01.jpg scan_box=730,1562,1085,1709 size=700x290
2026-12-01 15:17:43 UTC  CROP  P12 P12_c02.jpg scan_box=692,1708,1287,1829 size=700x142
2026-12-01 15:17:43 UTC  CROP  P12 P12_c03.jpg scan_box=1403,1640,1625,1749 size=700x344
2026-12-01 15:17:43 UTC  CROP  P13 P13_c01.jpg scan_box=605,1870,814,1962 size=700x308
2026-12-01 15:17:43 UTC  CROP  P13 P13_c02.jpg scan_box=1002,2055,1429,2147 size=700x151
2026-12-01 15:17:43 UTC  CROP  P13 P13_c03.jpg scan_box=906,2134,1590,2248 size=700x117
2026-12-01 15:18:04 UTC  CROP  P10 P10_c02.jpg scan_box=633,1117,745,1216 size=700x619 on=G02
2026-12-01 15:18:04 UTC  CROP  P11 P11_c04.jpg scan_box=599,1245,657,1302 size=700x688
2026-12-01 15:18:05 UTC  CROP  P13 P13_c04.jpg scan_box=1227,2060,1394,2154 size=700x394
2026-12-01 15:18:05 UTC  CROP  P13 P13_c05.jpg scan_box=830,1963,1180,2048 size=700x170
2026-12-01 15:18:05 UTC  CROP  P13 P13_c06.jpg scan_box=485,2128,948,2222 size=700x142
2026-12-01 15:18:05 UTC  CROP  P01 P01_c03.jpg scan_box=487,252,763,325 size=700x185
2026-12-01 15:18:05 UTC  CROP  P12 P12_c04.jpg scan_box=827,1726,1046,1857 size=700x419 on=G03
2026-12-01 15:18:37 UTC  READINGS  places=13 letters=19 seen_sha256=9dfead494179b31975126253055757e65b3e8c400c50c09d92454a97ec6eee11
2026-12-01 15:18:59 UTC  CROP  P13 P13_c07.jpg scan_box=817,1875,1335,1980 size=700x142
2026-12-01 15:18:59 UTC  CROP  P13 P13_c08.jpg scan_box=656,1963,1170,2066 size=700x140
2026-12-01 15:18:59 UTC  CROP  P11 P11_c05.jpg scan_box=1107,1338,1539,1455 size=700x190
2026-12-01 15:18:59 UTC  CROP  P10 P10_c03.jpg scan_box=522,1116,629,1226 size=681x700 on=G02
2026-12-01 15:18:59 UTC  CROP  P12 P12_c05.jpg scan_box=896,1618,1205,1741 size=700x279 on=G03
2026-12-01 15:20:35 UTC  APPLY  places=13 changed=4 page_sha256=2f50930b1cff57f75d9494f0ff7f2080ae0b57120fc90c83a6f88ac76ad9be76 answers_sha256=f92b326d47605daf789e2ac29f4c0b9a95e3399defc878eb191118cde4360cdd unknown_commands=0
2026-12-01 15:20:35 UTC  DONE  all conditions hold
2026-12-01 15:43:50 UTC  DONE  all conditions hold
2026-12-01 15:45:50 UTC  DONE  all conditions hold
```
