# How the run worked: FIXA75_77_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA75_77_009

Page: cote 77, scan 9. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:20:58 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=20
2026-12-01 15:21:15 UTC  CROP  P01 P01_c01.jpg scan_box=978,15,1207,107 size=700x281
2026-12-01 15:21:15 UTC  CROP  P02 P02_c01.jpg scan_box=1224,72,1474,167 size=700x266
2026-12-01 15:21:15 UTC  CROP  P06 P06_c01.jpg scan_box=903,362,1078,467 size=700x420
2026-12-01 15:21:15 UTC  CROP  P08 P08_c01.jpg scan_box=840,468,993,577 size=700x499
2026-12-01 15:21:15 UTC  CROP  P09 P09_c01.jpg scan_box=1055,569,1299,635 size=700x189
2026-12-01 15:21:15 UTC  CROP  P12 P12_c01.jpg scan_box=933,648,1241,743 size=700x216
2026-12-01 15:21:15 UTC  CROP  P13 P13_c01.jpg scan_box=1330,637,1625,748 size=700x263
2026-12-01 15:21:15 UTC  CROP  P14 P14_c01.jpg scan_box=474,752,879,849 size=700x168
2026-12-01 15:21:16 UTC  CROP  P16 P16_c01.jpg scan_box=1479,862,1589,949 size=700x554
2026-12-01 15:21:16 UTC  CROP  P18 P18_c01.jpg scan_box=278,1116,368,1169 size=700x412
2026-12-01 15:21:16 UTC  CROP  P19 P19_c01.jpg scan_box=1044,1163,1244,1259 size=700x336
2026-12-01 15:21:16 UTC  CROP  P20 P20_c01.jpg scan_box=629,1340,735,1459 size=624x700
2026-12-01 15:21:16 UTC  CROP  P21 P21_c01.jpg scan_box=691,1434,870,1548 size=700x446
2026-12-01 15:21:16 UTC  CROP  P21 P21_c02.jpg scan_box=1193,1431,1396,1540 size=700x376
2026-12-01 15:21:16 UTC  CROP  P21 P21_c03.jpg scan_box=1589,1471,1665,1537 size=700x608
2026-12-01 15:21:16 UTC  CROP  P22 P22_c01.jpg scan_box=553,1662,999,1777 size=700x180
2026-12-01 15:21:16 UTC  CROP  P23 P23_c01.jpg scan_box=936,1778,1063,1863 size=700x469
2026-12-01 15:21:16 UTC  CROP  P25 P25_c01.jpg scan_box=300,1871,491,1974 size=700x377
2026-12-01 15:21:16 UTC  CROP  P26 P26_c01.jpg scan_box=728,1858,954,1958 size=700x310
2026-12-01 15:21:16 UTC  CROP  P27 P27_c01.jpg scan_box=1143,1878,1274,1948 size=700x374
2026-12-01 15:21:16 UTC  CROP  P29 P29_c01.jpg scan_box=584,2062,881,2158 size=700x226
2026-12-01 15:21:16 UTC  CROP  P29 P29_c02.jpg scan_box=923,2063,1179,2165 size=700x279
2026-12-01 15:21:16 UTC  CROP  P30 P30_c01.jpg scan_box=1205,2153,1469,2239 size=700x228
2026-12-01 15:21:16 UTC  CROP  P30 P30_c02.jpg scan_box=303,2243,689,2347 size=700x189
2026-12-01 15:21:16 UTC  CROP  P30 P30_c03.jpg scan_box=708,2238,957,2342 size=700x292
2026-12-01 15:21:16 UTC  CROP  P31 P31_c01.jpg scan_box=7,382,255,622 size=700x677 on=page.jpg
2026-12-01 15:21:46 UTC  READINGS  places=21 letters=28 seen_sha256=904d865afabfb179489a1a66dc57ac526257132e3e46aeda186478743942cbea
2026-12-01 15:22:11 UTC  CROP  P01 P01_c02.jpg scan_box=961,14,1234,143 size=700x331
2026-12-01 15:22:11 UTC  CROP  P12 P12_c02.jpg scan_box=1072,662,1248,742 size=700x318
2026-12-01 15:22:11 UTC  CROP  P13 P13_c02.jpg scan_box=1333,662,1405,736 size=681x700
2026-12-01 15:22:11 UTC  CROP  P30 P30_c04.jpg scan_box=461,2245,684,2343 size=700x308
2026-12-01 15:22:11 UTC  CROP  P16 P16_c02.jpg scan_box=1489,871,1577,940 size=700x549
2026-12-01 15:23:03 UTC  APPLY  places=21 changed=5 page_sha256=ac8094ca194ae56a1ec5b2880c4052ad05f2849b294759431b268214fb055238 answers_sha256=ec1b1c3076829f3136481cffaddca2430536f25e42a14c3fecb2fde35967f1cc unknown_commands=0
2026-12-01 15:23:03 UTC  DONE  all conditions hold
2026-12-01 15:48:20 UTC  DONE  all conditions hold
```
