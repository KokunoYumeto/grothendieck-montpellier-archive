# How the run worked: Q156x6_07_156-6_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_07_156-6_066

Page: cote 156-6, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 12:07:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 15 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 16 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 7 |
| PAGE | 5 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: P02 (none (G01 x0.86)), P06 (none (G01 x0.86)), P07 (none (G01 x0.86)), P13 (none (G02 x0.90)), P25 (none (G04 x0.76)), P33 (none (G04 x0.76)).

## The log

```
2026-12-03 12:01:03 UTC  PLACES  places=28 pictures=5 his=15 placed_by_map=37
2026-12-03 12:02:21 UTC  CROP  P01 P01_c01.jpg scan_box=295,61,375,142 size=691x700
2026-12-03 12:02:21 UTC  CROP  P03 P03_c01.jpg scan_box=888,145,984,226 size=700x591
2026-12-03 12:02:21 UTC  CROP  P04 P04_c01.jpg scan_box=1235,141,1334,230 size=700x629
2026-12-03 12:02:22 UTC  CROP  P05 P05_c01.jpg scan_box=406,265,650,352 size=700x250
2026-12-03 12:02:22 UTC  CROP  P05 P05_c02.jpg scan_box=1109,238,1392,327 size=700x220
2026-12-03 12:02:22 UTC  CROP  P08 P08_c01.jpg scan_box=468,483,851,590 size=700x196
2026-12-03 12:02:22 UTC  CROP  P09 P09_c01.jpg scan_box=298,629,574,739 size=700x279
2026-12-03 12:02:22 UTC  CROP  P11 P11_c01.jpg scan_box=1404,578,1590,676 size=700x369
2026-12-03 12:02:22 UTC  CROP  P12 P12_c01.jpg scan_box=420,734,548,826 size=700x503
2026-12-03 12:02:23 UTC  CROP  P12 P12_c02.jpg scan_box=658,716,850,836 size=700x438
2026-12-03 12:02:23 UTC  CROP  P12 P12_c03.jpg scan_box=914,699,1236,803 size=700x226
2026-12-03 12:02:23 UTC  CROP  P14 P14_c01.jpg scan_box=1194,813,1469,925 size=700x285
2026-12-03 12:02:23 UTC  CROP  P17 P17_c01.jpg scan_box=888,1052,1240,1345 size=700x583
2026-12-03 12:02:23 UTC  CROP  P18 P18_c01.jpg scan_box=514,1334,620,1437 size=700x680
2026-12-03 12:02:24 UTC  CROP  P20 P20_c01.jpg scan_box=1186,1395,1371,1481 size=700x325
2026-12-03 12:02:24 UTC  CROP  P21 P21_c01.jpg scan_box=1453,1365,1530,1478 size=477x700
2026-12-03 12:02:24 UTC  CROP  P22 P22_c01.jpg scan_box=1542,1355,1649,1472 size=640x700
2026-12-03 12:02:25 UTC  CROP  P24 P24_c01.jpg scan_box=534,1617,823,1725 size=700x262
2026-12-03 12:02:25 UTC  CROP  P28 P28_c01.jpg scan_box=270,1937,449,2033 size=700x375
2026-12-03 12:02:25 UTC  CROP  P29 P29_c01.jpg scan_box=442,1871,829,1993 size=700x221
2026-12-03 12:02:25 UTC  CROP  P30 P30_c01.jpg scan_box=1100,1841,1324,1946 size=700x328
2026-12-03 12:02:25 UTC  CROP  P31 P31_c01.jpg scan_box=1491,1829,1655,1938 size=700x465
2026-12-03 12:02:25 UTC  CROP  P32 P32_c01.jpg scan_box=304,2035,461,2106 size=700x317
2026-12-03 12:02:26 UTC  CROP  P34 P34_c01.jpg scan_box=1349,1932,1677,2051 size=700x254
2026-12-03 12:02:26 UTC  CROP  P35 P35_c01.jpg scan_box=566,2093,885,2175 size=700x180
2026-12-03 12:03:43 UTC  READINGS  places=28 letters=48 seen_sha256=7cec711b080c0ac50b032693f553d89045dbc5c7222f175182084177da181d2e
2026-12-03 12:05:09 UTC  CROP  P12 P12_c04.jpg scan_box=778,728,850,800 size=700x700
2026-12-03 12:05:09 UTC  CROP  P35 P35_c02.jpg scan_box=903,2073,1110,2159 size=700x291
2026-12-03 12:05:09 UTC  CROP  P30 P30_c02.jpg scan_box=1241,1841,1324,1936 size=612x700
2026-12-03 12:07:13 UTC  APPLY  places=28 changed=19 page_sha256=39228a48f7f709c5769ae2cd4cc76a1b08c7a52fa5bfaf870c4cedfe5a8f15b1 answers_sha256=c6551f4981a8f6b1d82201cd228355e07e67ea9e6d1ef01146e13ffe472f37a1 unknown_commands=0
2026-12-03 12:07:13 UTC  DONE  all conditions hold
```
