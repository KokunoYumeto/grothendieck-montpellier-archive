# How the run worked: Q29_17_29_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_17_29_106

Page: cote 29, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 26 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 21 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:04 UTC  PLACES  places=29 pictures=8 his=0 placed_by_map=38
2026-12-03 15:08:27 UTC  CROP  P01 P01_c01.jpg scan_box=610,1966,893,2050 size=700x208 on=page.jpg
2026-12-03 15:08:27 UTC  CROP  P03 P03_c01.jpg scan_box=81,1789,191,1847 size=700x369 on=G08
2026-12-03 15:08:28 UTC  CROP  P04 P04_c01.jpg scan_box=976,1727,1035,1791 size=645x700 on=G08
2026-12-03 15:08:28 UTC  CROP  P05 P05_c01.jpg scan_box=1059,1615,1133,1671 size=700x530 on=G07
2026-12-03 15:08:28 UTC  CROP  P07 P07_c01.jpg scan_box=644,1487,832,1551 size=700x238 on=G06
2026-12-03 15:08:28 UTC  CROP  P08 P08_c01.jpg scan_box=469,1485,626,1551 size=700x294 on=G06
2026-12-03 15:08:28 UTC  CROP  P11 P11_c01.jpg scan_box=650,1360,771,1424 size=700x370 on=G06
2026-12-03 15:08:29 UTC  CROP  P12 P12_c01.jpg scan_box=92,1354,429,1426 size=700x150 on=G06
2026-12-03 15:08:29 UTC  CROP  P13 P13_c01.jpg scan_box=932,1314,1052,1371 size=700x332 on=G06
2026-12-03 15:08:29 UTC  CROP  P14 P14_c01.jpg scan_box=377,1297,619,1366 size=700x200 on=G06
2026-12-03 15:08:29 UTC  CROP  P17 P17_c01.jpg scan_box=1029,1145,1137,1213 size=700x441 on=G06
2026-12-03 15:08:29 UTC  CROP  P19 P19_c01.jpg scan_box=1253,1074,1373,1128 size=700x315 on=G06
2026-12-03 15:08:29 UTC  CROP  P25 P25_c01.jpg scan_box=394,762,526,830 size=700x361 on=G04
2026-12-03 15:08:30 UTC  CROP  P27 P27_c01.jpg scan_box=665,644,813,704 size=700x284 on=G03
2026-12-03 15:08:30 UTC  CROP  P28 P28_c01.jpg scan_box=1041,567,1139,640 size=700x521 on=G03
2026-12-03 15:08:30 UTC  CROP  P29 P29_c01.jpg scan_box=813,564,901,642 size=700x620 on=G03
2026-12-03 15:08:30 UTC  CROP  P30 P30_c01.jpg scan_box=453,454,635,523 size=700x265 on=G02
2026-12-03 15:08:30 UTC  CROP  P35 P35_c01.jpg scan_box=181,328,373,422 size=700x343 on=G01
2026-12-03 15:08:31 UTC  CROP  P38 P38_c01.jpg scan_box=489,227,644,298 size=700x321 on=G01
2026-12-03 15:08:31 UTC  CROP  P41 P41_c01.jpg scan_box=1405,363,1538,433 size=700x368 on=G01
2026-12-03 15:08:31 UTC  CROP  P42 P42_c01.jpg scan_box=1371,238,1554,348 size=700x421 on=G01
2026-12-03 15:08:31 UTC  CROP  P43 P43_c01.jpg scan_box=91,130,588,221 size=700x128 on=G01
2026-12-03 15:09:36 UTC  READINGS  places=29 letters=57 seen_sha256=fd055d25fed2d42a05cb3a5c6f54140473ba962e13adafaedbf77a645f20eb39
2026-12-03 15:10:51 UTC  CROP  P01 P01_c02.jpg scan_box=652,1985,744,2046 size=700x464 on=page.jpg
2026-12-03 15:10:52 UTC  CROP  P41 P41_c02.jpg scan_box=336,120,678,226 size=700x217 on=G01
2026-12-03 15:10:52 UTC  CROP  P41 P41_c03.jpg scan_box=82,131,396,220 size=700x198 on=G01
2026-12-03 15:10:52 UTC  CROP  P42 P42_c02.jpg scan_box=176,320,396,423 size=700x328 on=G01
2026-12-03 15:10:52 UTC  CROP  P43 P43_c02.jpg scan_box=483,218,664,304 size=700x333 on=G01
2026-12-03 15:10:52 UTC  CROP  X01 X01_c01.jpg scan_box=1400,360,1533,434 size=700x389 on=G01
2026-12-03 15:12:56 UTC  APPLY  places=29 changed=2 page_sha256=c9bf851f05340f4df374356dd33df3f0859b8b74674c28607cbaf65255452433 answers_sha256=1141fbe18fb0d88695c01e3f648efc712940103200cd3496b534cd441727f0c8 unknown_commands=0
2026-12-03 15:12:56 UTC  DONE  all conditions hold
2026-12-03 15:39:07 UTC  DONE  all conditions hold
```
