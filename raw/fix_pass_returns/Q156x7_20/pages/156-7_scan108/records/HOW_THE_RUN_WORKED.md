# How the run worked: Q156x7_20_156-7_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_20_156-7_108

Page: cote 156-7, scan 108. Written by tools/done.py from out/progress.log, 2026-12-03 12:39:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:16:41 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=20
2026-12-03 12:24:28 UTC  CROP  P01 P01_c01.jpg scan_box=633,173,747,244 size=700x436
2026-12-03 12:24:29 UTC  CROP  P02 P02_c01.jpg scan_box=841,266,1025,338 size=700x274
2026-12-03 12:24:29 UTC  CROP  P03 P03_c01.jpg scan_box=1438,234,1590,335 size=700x465
2026-12-03 12:24:29 UTC  CROP  P05 P05_c01.jpg scan_box=1203,318,1602,413 size=700x167
2026-12-03 12:24:30 UTC  CROP  P08 P08_c01.jpg scan_box=841,573,1003,652 size=700x341
2026-12-03 12:24:30 UTC  CROP  P09 P09_c01.jpg scan_box=652,734,851,810 size=700x267
2026-12-03 12:24:31 UTC  CROP  P10 P10_c01.jpg scan_box=1386,887,1458,963 size=663x700
2026-12-03 12:24:31 UTC  CROP  P11 P11_c01.jpg scan_box=899,972,1260,1064 size=700x178
2026-12-03 12:24:31 UTC  CROP  P12 P12_c01.jpg scan_box=841,1122,978,1209 size=700x445
2026-12-03 12:24:32 UTC  CROP  P13 P13_c01.jpg scan_box=822,1237,995,1315 size=700x316
2026-12-03 12:24:32 UTC  CROP  P14 P14_c01.jpg scan_box=694,1428,916,1500 size=700x227
2026-12-03 12:24:33 UTC  CROP  P15 P15_c01.jpg scan_box=401,1612,580,1698 size=700x336
2026-12-03 12:24:33 UTC  CROP  P16 P16_c01.jpg scan_box=402,1684,500,1824 size=490x700
2026-12-03 12:24:33 UTC  CROP  P17 P17_c01.jpg scan_box=402,1600,909,1695 size=700x131
2026-12-03 12:24:34 UTC  CROP  P17 P17_c02.jpg scan_box=1468,1524,1653,1623 size=700x375
2026-12-03 12:24:34 UTC  CROP  P18 P18_c01.jpg scan_box=1109,1761,1299,1845 size=700x309
2026-12-03 12:24:34 UTC  CROP  P19 P19_c01.jpg scan_box=624,1931,746,2025 size=700x539
2026-12-03 12:24:35 UTC  CROP  P20 P20_c01.jpg scan_box=759,1835,1227,1946 size=700x166
2026-12-03 12:24:35 UTC  CROP  P21 P21_c01.jpg scan_box=1324,1814,1619,1908 size=700x223
2026-12-03 12:26:10 UTC  READINGS  places=18 letters=35 seen_sha256=2d2d7f83560fdddaea4cf69151cbb030844d6974902bfaa84d41dd1d607be10a
2026-12-03 12:28:19 UTC  CROP  X01 X01_c01.jpg scan_box=614,15,798,156 size=700x536 on=page.jpg
2026-12-03 12:28:19 UTC  CROP  X02 X02_c01.jpg scan_box=1335,1030,1453,1124 size=700x558 on=G03
2026-12-03 12:28:20 UTC  CROP  X03 X03_c01.jpg scan_box=1033,2091,1194,2184 size=700x404 on=G04
2026-12-03 12:31:25 UTC  APPLY  places=18 changed=15 page_sha256=a1412d6e4e51adae4f60281f8a312755d9c3d7860011c85a2619f188676439b8 answers_sha256=068c6fd9d9f00874682ba68cf4419f4571849f8e54d09d894cd19a711c7934e4 unknown_commands=0
2026-12-03 12:31:25 UTC  DONE  all conditions hold
2026-12-03 12:39:50 UTC  DONE  all conditions hold
```
