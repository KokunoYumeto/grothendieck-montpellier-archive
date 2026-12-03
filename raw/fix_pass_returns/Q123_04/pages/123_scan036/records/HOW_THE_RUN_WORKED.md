# How the run worked: Q123_04_123_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_04_123_036

Page: cote 123, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 12:12:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 19 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 12 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 25 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:53 UTC  PLACES  places=31 pictures=6 his=19 placed_by_map=31
2026-12-03 12:08:32 UTC  CROP  P01 P01_c01.jpg scan_box=755,262,864,324 size=700x398
2026-12-03 12:08:32 UTC  CROP  P02 P02_c01.jpg scan_box=801,341,875,404 size=700x596
2026-12-03 12:08:32 UTC  CROP  P03 P03_c01.jpg scan_box=870,338,935,390 size=700x560
2026-12-03 12:08:32 UTC  CROP  P04 P04_c01.jpg scan_box=1553,346,1678,413 size=700x375
2026-12-03 12:08:32 UTC  CROP  P05 P05_c01.jpg scan_box=558,445,734,546 size=700x402
2026-12-03 12:08:33 UTC  CROP  P06 P06_c01.jpg scan_box=632,607,800,681 size=700x308
2026-12-03 12:08:33 UTC  CROP  P07 P07_c01.jpg scan_box=776,678,941,764 size=700x365
2026-12-03 12:08:33 UTC  CROP  P08 P08_c01.jpg scan_box=472,759,626,824 size=700x295
2026-12-03 12:08:33 UTC  CROP  P09 P09_c01.jpg scan_box=632,759,768,824 size=700x335
2026-12-03 12:08:33 UTC  CROP  P10 P10_c01.jpg scan_box=476,906,1071,962 size=700x66
2026-12-03 12:08:33 UTC  CROP  P11 P11_c01.jpg scan_box=603,867,757,955 size=700x400
2026-12-03 12:08:33 UTC  CROP  P12 P12_c01.jpg scan_box=1406,910,1476,961 size=700x510
2026-12-03 12:08:34 UTC  CROP  P13 P13_c01.jpg scan_box=1536,910,1602,966 size=700x594
2026-12-03 12:08:34 UTC  CROP  P14 P14_c01.jpg scan_box=72,841,206,973 size=700x690
2026-12-03 12:08:34 UTC  CROP  P15 P15_c01.jpg scan_box=699,971,1065,1041 size=700x134
2026-12-03 12:08:34 UTC  CROP  P16 P16_c01.jpg scan_box=706,1045,1173,1109 size=700x96
2026-12-03 12:08:34 UTC  CROP  P17 P17_c01.jpg scan_box=585,1081,838,1181 size=700x277
2026-12-03 12:08:34 UTC  CROP  P17 P17_c02.jpg scan_box=959,1097,1359,1192 size=700x166
2026-12-03 12:08:34 UTC  CROP  P18 P18_c01.jpg scan_box=687,1225,1173,1324 size=700x143
2026-12-03 12:08:35 UTC  CROP  P19 P19_c01.jpg scan_box=642,1313,724,1372 size=700x504
2026-12-03 12:08:35 UTC  CROP  P20 P20_c01.jpg scan_box=1412,1323,1661,1385 size=700x174
2026-12-03 12:08:35 UTC  CROP  P21 P21_c01.jpg scan_box=657,1382,1047,1462 size=700x144
2026-12-03 12:08:35 UTC  CROP  P21 P21_c02.jpg scan_box=1094,1385,1561,1467 size=700x123
2026-12-03 12:08:35 UTC  CROP  P22 P22_c01.jpg scan_box=287,1533,818,1613 size=700x105
2026-12-03 12:08:35 UTC  CROP  P22 P22_c02.jpg scan_box=1188,1963,1675,2027 size=700x92 on=G04
2026-12-03 12:08:36 UTC  CROP  P23 P23_c01.jpg scan_box=662,1613,915,1680 size=700x185
2026-12-03 12:08:36 UTC  CROP  P24 P24_c01.jpg scan_box=645,1690,801,1764 size=700x332
2026-12-03 12:08:36 UTC  CROP  P25 P25_c01.jpg scan_box=585,1750,993,1895 size=700x249
2026-12-03 12:08:36 UTC  CROP  P26 P26_c01.jpg scan_box=542,1901,777,1963 size=700x185
2026-12-03 12:08:36 UTC  CROP  P27 P27_c01.jpg scan_box=447,2110,758,2200 size=700x203
2026-12-03 12:08:36 UTC  CROP  P27 P27_c02.jpg scan_box=1248,2109,1642,2199 size=700x160
2026-12-03 12:08:36 UTC  CROP  P28 P28_c01.jpg scan_box=495,2201,901,2265 size=700x110
2026-12-03 12:08:37 UTC  CROP  P29 P29_c01.jpg scan_box=1313,2198,1390,2253 size=700x500
2026-12-03 12:08:37 UTC  CROP  P30 P30_c01.jpg scan_box=214,2246,809,2329 size=700x98
2026-12-03 12:08:37 UTC  CROP  P31 P31_c01.jpg scan_box=602,2478,959,2555 size=700x151
2026-12-03 12:09:01 UTC  CROP  P22 P22_c03.jpg scan_box=1573,1557,1681,1620 size=700x408 on=G04
2026-12-03 12:09:01 UTC  CROP  P21 P21_c03.jpg scan_box=1084,1382,1226,1467 size=700x419 on=G03
2026-12-03 12:09:01 UTC  CROP  P27 P27_c03.jpg scan_box=810,2103,1208,2193 size=700x158 on=G05
2026-12-03 12:09:01 UTC  CROP  P31 P31_c02.jpg scan_box=955,2442,1221,2556 size=700x300 on=G06
2026-12-03 12:09:40 UTC  READINGS  places=31 letters=62 seen_sha256=ad5c9f23517e0e9b755cde1d538b15e775b6e53a230973061a3cf2f7acabf670
2026-12-03 12:12:35 UTC  APPLY  places=31 changed=6 page_sha256=de6ceefec38d57100a7663232d6af2da55483dea08f7a1647989ebccc5fea6d1 answers_sha256=cab84a95d897058eefcfa5a3bc1390b54b1d71b72138b35fe662f21e90fe5841 unknown_commands=0
2026-12-03 12:12:35 UTC  DONE  all conditions hold
```
