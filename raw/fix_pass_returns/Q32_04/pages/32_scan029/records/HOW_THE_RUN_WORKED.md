# How the run worked: Q32_04_32_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_04_32_029

Page: cote 32, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:28 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=23
2026-12-03 15:38:22 UTC  CROP  P01 P01_c01.jpg scan_box=1211,2067,1349,2145 size=700x396 on=G06
2026-12-03 15:38:22 UTC  CROP  P02 P02_c01.jpg scan_box=1217,1969,1327,2049 size=700x509 on=G06
2026-12-03 15:38:23 UTC  CROP  P02 P02_c02.jpg scan_box=668,1968,870,2043 size=700x260 on=G06
2026-12-03 15:38:23 UTC  CROP  P03 P03_c01.jpg scan_box=772,1859,1093,1932 size=700x159 on=G06
2026-12-03 15:38:23 UTC  CROP  P03 P03_c02.jpg scan_box=380,1867,683,1931 size=700x148 on=G06
2026-12-03 15:38:24 UTC  CROP  P04 P04_c01.jpg scan_box=1383,1751,1657,1846 size=700x243 on=G06
2026-12-03 15:38:24 UTC  CROP  P05 P05_c01.jpg scan_box=1416,1564,1557,1632 size=700x338 on=G05
2026-12-03 15:38:25 UTC  CROP  P06 P06_c01.jpg scan_box=1458,1480,1726,1540 size=700x157 on=G05
2026-12-03 15:38:25 UTC  CROP  P07 P07_c01.jpg scan_box=1031,1371,1309,1482 size=700x279 on=G05
2026-12-03 15:38:25 UTC  CROP  P08 P08_c01.jpg scan_box=792,1417,928,1483 size=700x340 on=G05
2026-12-03 15:38:26 UTC  CROP  P09 P09_c01.jpg scan_box=170,1316,433,1391 size=700x200 on=G04
2026-12-03 15:38:26 UTC  CROP  P10 P10_c01.jpg scan_box=452,1209,813,1298 size=700x173 on=G04
2026-12-03 15:38:27 UTC  CROP  P11 P11_c01.jpg scan_box=427,963,620,1041 size=700x283 on=G03
2026-12-03 15:38:27 UTC  CROP  P12 P12_c01.jpg scan_box=1369,871,1721,953 size=700x163 on=G02
2026-12-03 15:38:27 UTC  CROP  P12 P12_c02.jpg scan_box=1258,760,1540,865 size=700x261 on=G02
2026-12-03 15:38:28 UTC  CROP  P13 P13_c01.jpg scan_box=1680,657,1718,745 size=302x700 on=G02
2026-12-03 15:38:28 UTC  CROP  P14 P14_c01.jpg scan_box=1644,677,1687,735 size=519x700 on=G02
2026-12-03 15:38:28 UTC  CROP  P15 P15_c01.jpg scan_box=1536,658,1591,755 size=397x700 on=G02
2026-12-03 15:38:29 UTC  CROP  P16 P16_c01.jpg scan_box=1178,675,1538,737 size=700x121 on=G02
2026-12-03 15:38:29 UTC  CROP  P17 P17_c01.jpg scan_box=1669,615,1722,666 size=700x674 on=G02
2026-12-03 15:38:29 UTC  CROP  P18 P18_c01.jpg scan_box=1542,610,1588,663 size=608x700 on=G02
2026-12-03 15:38:29 UTC  CROP  P19 P19_c01.jpg scan_box=1665,565,1733,624 size=700x607 on=G02
2026-12-03 15:38:30 UTC  CROP  P20 P20_c01.jpg scan_box=1178,531,1420,592 size=700x176 on=G02
2026-12-03 15:38:30 UTC  CROP  P21 P21_c01.jpg scan_box=327,479,549,640 size=700x508 on=G02
2026-12-03 15:38:31 UTC  CROP  P21 P21_c02.jpg scan_box=151,564,325,681 size=700x471 on=G02
2026-12-03 15:38:31 UTC  CROP  P22 P22_c01.jpg scan_box=387,316,667,386 size=700x175 on=G01
2026-12-03 15:38:31 UTC  CROP  P22 P22_c02.jpg scan_box=123,285,329,391 size=700x360 on=G01
2026-12-03 15:38:31 UTC  CROP  P23 P23_c01.jpg scan_box=1112,228,1453,294 size=700x135 on=G01
2026-12-03 15:38:32 UTC  CROP  P24 P24_c01.jpg scan_box=83,394,154,471 size=645x700 on=G01
2026-12-03 15:41:05 UTC  READINGS  places=24 letters=47 seen_sha256=0b9e43b4801acaff5d98f9bcd5af4572123c85a4e7ba9bec8ad974443d376736
2026-12-03 15:42:57 UTC  CROP  P04 P04_c02.jpg scan_box=1385,1770,1447,1825 size=700x621 on=G06
2026-12-03 15:42:57 UTC  CROP  P11 P11_c02.jpg scan_box=589,974,870,1041 size=700x167 on=G04
2026-12-03 15:42:57 UTC  CROP  P22 P22_c03.jpg scan_box=933,319,1079,387 size=700x326 on=G01
2026-12-03 15:45:46 UTC  APPLY  places=24 changed=10 page_sha256=9a66de7d4c624174468942f7b3941e985763ab304b7ea8b6b1029b68f0dd4ca9 answers_sha256=b048695654fad39eb9b276323d738a2702487cb5dbcea74898ed7321edb64fd6 unknown_commands=0
2026-12-03 15:45:47 UTC  DONE  all conditions hold
2026-12-03 15:59:22 UTC  DONE  all conditions hold
```
