# How the run worked: FIXS07_34_028

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS07_34_028

Page: cote 34, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 10:24:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:19:47 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=0
2026-12-01 10:20:49 UTC  CROP  P01 P01_c01.jpg scan_box=1299,37,1622,171 size=700x290 on=page.jpg
2026-12-01 10:20:49 UTC  CROP  P02 P02_c01.jpg scan_box=443,316,739,413 size=700x229
2026-12-01 10:20:49 UTC  CROP  P03 P03_c01.jpg scan_box=1227,305,1370,390 size=700x416
2026-12-01 10:20:50 UTC  CROP  P04 P04_c01.jpg scan_box=619,405,925,482 size=700x176
2026-12-01 10:20:50 UTC  CROP  P05 P05_c01.jpg scan_box=562,558,1178,699 size=700x160 on=page.jpg
2026-12-01 10:20:50 UTC  CROP  P06 P06_c01.jpg scan_box=657,762,1191,902 size=700x184
2026-12-01 10:20:51 UTC  CROP  P08 P08_c01.jpg scan_box=1308,716,1664,880 size=700x322
2026-12-01 10:20:51 UTC  CROP  P10 P10_c01.jpg scan_box=632,1011,735,1120 size=661x700
2026-12-01 10:20:52 UTC  CROP  P11 P11_c01.jpg scan_box=549,1087,1103,1176 size=700x112
2026-12-01 10:21:05 UTC  CROP  P01 P01_c02.jpg scan_box=1413,60,1656,144 size=700x242 on=page.jpg
2026-12-01 10:21:05 UTC  CROP  P12 P12_c01.jpg scan_box=867,1165,1315,1261 size=700x150
2026-12-01 10:21:05 UTC  CROP  P13 P13_c01.jpg scan_box=1236,1243,1413,1321 size=700x308
2026-12-01 10:21:05 UTC  CROP  P14 P14_c01.jpg scan_box=996,1321,1145,1413 size=700x432
2026-12-01 10:21:06 UTC  CROP  P15 P15_c01.jpg scan_box=542,1431,1229,1534 size=700x105
2026-12-01 10:21:06 UTC  CROP  P16 P16_c01.jpg scan_box=319,1555,484,1670 size=700x488
2026-12-01 10:21:06 UTC  CROP  P17 P17_c01.jpg scan_box=983,1502,1212,1580 size=700x238
2026-12-01 10:21:06 UTC  CROP  P18 P18_c01.jpg scan_box=812,1624,888,1695 size=700x654
2026-12-01 10:21:07 UTC  CROP  P18 P18_c02.jpg scan_box=1016,1623,1154,1714 size=700x462
2026-12-01 10:21:07 UTC  CROP  P19 P19_c01.jpg scan_box=343,1715,939,1794 size=700x93
2026-12-01 10:21:07 UTC  CROP  P20 P20_c01.jpg scan_box=671,1777,765,1831 size=700x402
2026-12-01 10:21:07 UTC  CROP  P21 P21_c01.jpg scan_box=1250,1709,1522,1829 size=700x309
2026-12-01 10:21:07 UTC  CROP  P22 P22_c01.jpg scan_box=856,1827,1006,1914 size=700x406
2026-12-01 10:21:08 UTC  CROP  P23 P23_c01.jpg scan_box=871,1903,1054,1971 size=700x260
2026-12-01 10:21:08 UTC  CROP  P24 P24_c01.jpg scan_box=680,1976,1141,2111 size=700x205
2026-12-01 10:21:08 UTC  CROP  P24 P24_c02.jpg scan_box=1263,1962,1595,2048 size=700x181
2026-12-01 10:21:28 UTC  CROP  P05 P05_c02.jpg scan_box=617,634,895,813 size=700x451
2026-12-01 10:21:28 UTC  CROP  P07 P07_c01.jpg scan_box=1090,816,1583,906 size=700x128
2026-12-01 10:21:29 UTC  CROP  P09 P09_c01.jpg scan_box=606,950,728,1018 size=700x390
2026-12-01 10:21:29 UTC  CROP  P19 P19_c02.jpg scan_box=490,1733,568,1782 size=700x440
2026-12-01 10:21:29 UTC  CROP  P24 P24_c03.jpg scan_box=724,1974,853,2104 size=695x700
2026-12-01 10:22:10 UTC  READINGS  places=24 letters=40 seen_sha256=f4c611fc8ff3a53ac357cf285634ae8791f7ce2d4a756d37b4bb0ed4f5240d00
2026-12-01 10:23:15 UTC  CROP  P24 P24_c04.jpg scan_box=979,1998,1159,2071 size=700x284
2026-12-01 10:23:15 UTC  CROP  P12 P12_c02.jpg scan_box=867,1172,1068,1259 size=700x303
2026-12-01 10:23:15 UTC  CROP  P14 P14_c02.jpg scan_box=858,1344,998,1408 size=700x320
2026-12-01 10:23:15 UTC  CROP  P22 P22_c02.jpg scan_box=906,1840,1013,1913 size=700x478
2026-12-01 10:24:03 UTC  APPLY  places=24 changed=9 page_sha256=dfcfc35841ed88942e9e2cf5b5516fa4b62038c7684aa0840c70455fc9ff31dd answers_sha256=3a95533a5f0ac412381729633c8821df92bcb22d85b4314ed73190828995b9e0 unknown_commands=0
2026-12-01 10:24:03 UTC  DONE  all conditions hold
```
