# How the run worked: Q161x3_07_161-3_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_07_161-3_040

Page: cote 161-3, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 49 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

49 places listed.

| by choice | places |
|---|---|
| a letter | 30 |
| mine | 8 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 11 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 34 |
| low | 8 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 32 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:55 UTC  PLACES  places=49 pictures=7 his=0 placed_by_map=62
2026-12-02 08:14:01 UTC  CROP  P01 P01_c01.jpg scan_box=331,2062,667,2132 size=700x146 on=G07
2026-12-02 08:14:01 UTC  CROP  P02 P02_c01.jpg scan_box=145,2005,505,2066 size=700x119 on=G07
2026-12-02 08:14:01 UTC  CROP  P03 P03_c01.jpg scan_box=1283,1939,1386,2002 size=700x428 on=G07
2026-12-02 08:14:01 UTC  CROP  P04 P04_c01.jpg scan_box=827,1975,1311,2031 size=700x81 on=G07
2026-12-02 08:14:01 UTC  CROP  P05 P05_c01.jpg scan_box=21,1940,596,2025 size=700x103 on=G07
2026-12-02 08:14:01 UTC  CROP  P09 P09_c01.jpg scan_box=630,1685,939,1757 size=700x163 on=G05
2026-12-02 08:14:01 UTC  CROP  P11 P11_c01.jpg scan_box=1067,1574,1330,1645 size=700x189 on=G05
2026-12-02 08:14:01 UTC  CROP  P13 P13_c01.jpg scan_box=284,1499,445,1603 size=700x452 on=G05
2026-12-02 08:14:02 UTC  CROP  P14 P14_c01.jpg scan_box=1274,1411,1463,1496 size=700x315 on=G04
2026-12-02 08:14:02 UTC  CROP  P15 P15_c01.jpg scan_box=1155,1425,1300,1523 size=700x473 on=G05
2026-12-02 08:14:02 UTC  CROP  P16 P16_c01.jpg scan_box=26,1412,105,1480 size=700x603 on=G04
2026-12-02 08:14:02 UTC  CROP  P17 P17_c01.jpg scan_box=25,1347,326,1426 size=700x184 on=G04
2026-12-02 08:14:03 UTC  CROP  P21 P21_c01.jpg scan_box=37,1279,277,1358 size=700x230 on=G04
2026-12-02 08:14:03 UTC  CROP  P22 P22_c01.jpg scan_box=974,1206,1332,1279 size=700x143 on=G04
2026-12-02 08:14:04 UTC  CROP  P23 P23_c01.jpg scan_box=805,1201,894,1276 size=700x590 on=G04
2026-12-02 08:14:04 UTC  CROP  P24 P24_c01.jpg scan_box=306,1211,614,1269 size=700x132 on=G04
2026-12-02 08:14:04 UTC  CROP  P26 P26_c01.jpg scan_box=1042,1136,1311,1211 size=700x195 on=G04
2026-12-02 08:14:04 UTC  CROP  P27 P27_c01.jpg scan_box=487,1142,602,1224 size=700x499 on=G04
2026-12-02 08:14:04 UTC  CROP  P28 P28_c01.jpg scan_box=171,1152,474,1225 size=700x169 on=G04
2026-12-02 08:14:04 UTC  CROP  P30 P30_c01.jpg scan_box=1033,1068,1083,1126 size=603x700 on=G04
2026-12-02 08:14:05 UTC  CROP  P31 P31_c01.jpg scan_box=387,1061,522,1137 size=700x394 on=G04
2026-12-02 08:14:05 UTC  CROP  P32 P32_c01.jpg scan_box=16,1059,87,1139 size=621x700 on=G04
2026-12-02 08:14:05 UTC  CROP  P36 P36_c01.jpg scan_box=641,862,748,940 size=700x510 on=G03
2026-12-02 08:14:05 UTC  CROP  P37 P37_c01.jpg scan_box=524,861,610,927 size=700x537 on=G03
2026-12-02 08:14:05 UTC  CROP  P38 P38_c01.jpg scan_box=15,869,94,942 size=700x647 on=G03
2026-12-02 08:14:05 UTC  CROP  P39 P39_c01.jpg scan_box=571,784,687,856 size=700x434 on=G03
2026-12-02 08:14:06 UTC  CROP  P40 P40_c01.jpg scan_box=239,791,340,860 size=700x478 on=G03
2026-12-02 08:14:07 UTC  CROP  P42 P42_c01.jpg scan_box=1197,725,1334,779 size=700x276 on=G02
2026-12-02 08:14:07 UTC  CROP  P45 P45_c01.jpg scan_box=259,731,365,782 size=700x337 on=G02
2026-12-02 08:14:07 UTC  CROP  P46 P46_c01.jpg scan_box=356,659,451,722 size=700x464 on=G02
2026-12-02 08:14:07 UTC  CROP  P47 P47_c01.jpg scan_box=67,665,166,731 size=700x467 on=G02
2026-12-02 08:14:07 UTC  CROP  P48 P48_c01.jpg scan_box=643,593,925,659 size=700x164 on=G02
2026-12-02 08:14:08 UTC  CROP  P49 P49_c01.jpg scan_box=97,594,252,660 size=700x298 on=G02
2026-12-02 08:14:08 UTC  CROP  P50 P50_c01.jpg scan_box=1197,514,1272,599 size=618x700 on=G02
2026-12-02 08:14:08 UTC  CROP  P51 P51_c01.jpg scan_box=1023,521,1206,612 size=700x348 on=G02
2026-12-02 08:14:08 UTC  CROP  P52 P52_c01.jpg scan_box=506,530,549,589 size=510x700 on=G02
2026-12-02 08:14:08 UTC  CROP  P53 P53_c01.jpg scan_box=517,426,1136,516 size=700x102 on=G02
2026-12-02 08:14:08 UTC  CROP  P54 P54_c01.jpg scan_box=1001,388,1136,438 size=700x259 on=G01
2026-12-02 08:14:08 UTC  CROP  P55 P55_c01.jpg scan_box=79,378,318,453 size=700x220 on=G01
2026-12-02 08:14:09 UTC  CROP  P56 P56_c01.jpg scan_box=1317,319,1407,371 size=700x404 on=G01
2026-12-02 08:14:09 UTC  CROP  P59 P59_c01.jpg scan_box=250,236,426,308 size=700x286 on=G01
2026-12-02 08:14:09 UTC  CROP  P60 P60_c01.jpg scan_box=508,179,681,244 size=700x263 on=G01
2026-12-02 08:14:09 UTC  CROP  P61 P61_c01.jpg scan_box=11,103,184,171 size=700x275 on=G01
2026-12-02 08:14:09 UTC  CROP  P61 P61_c02.jpg scan_box=1089,28,1186,100 size=700x520 on=G01
2026-12-02 08:14:09 UTC  CROP  P62 P62_c01.jpg scan_box=296,36,473,100 size=700x253 on=G01
2026-12-02 08:15:24 UTC  CROP  P47 P47_c02.jpg scan_box=72,669,272,753 size=700x294 on=G02
2026-12-02 08:15:24 UTC  CROP  P58 P58_c01.jpg scan_box=521,323,626,383 size=700x400 on=G01
2026-12-02 08:17:12 UTC  READINGS  places=49 letters=97 seen_sha256=81ab9aecd2601d22a65281af630f9fbcd54f74ca5e64d8649ec4b43f7db8dbc1
2026-12-02 08:19:29 UTC  CROP  P43 P43_c01.jpg scan_box=617,724,872,789 size=700x178 on=G02
2026-12-02 08:19:29 UTC  CROP  P51 P51_c02.jpg scan_box=1026,523,1232,657 size=700x455 on=G02
2026-12-02 08:19:30 UTC  CROP  P20 P20_c01.jpg scan_box=567,1273,647,1350 size=700x674 on=G04
2026-12-02 08:19:30 UTC  CROP  P59 P59_c02.jpg scan_box=441,237,621,314 size=700x299 on=G01
2026-12-02 08:22:06 UTC  APPLY  places=49 changed=14 page_sha256=2d67be8a4b0c4f1371b0b64900748ed644333b8df44a452f1f26a6e80e54e9c5 answers_sha256=6df10826d32d54e2fb102324c037bce73e9ef67d17ce4d487d0e1289b1132696 unknown_commands=0
2026-12-02 08:22:06 UTC  DONE  all conditions hold
2026-12-02 08:55:18 UTC  DONE  all conditions hold
```
