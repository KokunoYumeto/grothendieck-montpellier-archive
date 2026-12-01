# How the run worked: FIXA31_79_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_022

Page: cote 79, scan 22. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:27:26 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=10
2026-12-01 15:27:58 UTC  CROP  P01 P01_c01.jpg scan_box=950,58,1085,141 size=700x430
2026-12-01 15:27:58 UTC  CROP  P03 P03_c01.jpg scan_box=300,440,559,527 size=700x235
2026-12-01 15:27:58 UTC  CROP  P04 P04_c01.jpg scan_box=581,508,858,618 size=700x278
2026-12-01 15:27:58 UTC  CROP  P04 P04_c02.jpg scan_box=843,518,1115,618 size=700x257
2026-12-01 15:27:59 UTC  CROP  P04 P04_c03.jpg scan_box=1120,493,1379,606 size=700x305
2026-12-01 15:27:59 UTC  CROP  P04 P04_c04.jpg scan_box=1347,485,1567,604 size=700x379
2026-12-01 15:27:59 UTC  CROP  P04 P04_c05.jpg scan_box=1301,571,1660,722 size=700x294
2026-12-01 15:27:59 UTC  CROP  P05 P05_c01.jpg scan_box=320,839,1027,991 size=700x150
2026-12-01 15:27:59 UTC  CROP  P06 P06_c01.jpg scan_box=558,1012,907,1112 size=700x201
2026-12-01 15:27:59 UTC  CROP  P06 P06_c02.jpg scan_box=958,975,1313,1083 size=700x213
2026-12-01 15:28:15 UTC  CROP  P05 P05_c02.jpg scan_box=320,859,620,984 size=700x292
2026-12-01 15:28:15 UTC  CROP  P05 P05_c03.jpg scan_box=629,840,1013,937 size=700x177
2026-12-01 15:28:15 UTC  CROP  P06 P06_c03.jpg scan_box=558,1088,1090,1201 size=700x149
2026-12-01 15:28:15 UTC  CROP  P06 P06_c04.jpg scan_box=1088,1054,1600,1156 size=700x139
2026-12-01 15:28:15 UTC  CROP  P06 P06_c05.jpg scan_box=764,1017,846,1093 size=700x649
2026-12-01 15:28:15 UTC  CROP  P07 P07_c01.jpg scan_box=577,1207,900,1312 size=700x228
2026-12-01 15:28:15 UTC  CROP  P08 P08_c01.jpg scan_box=523,1386,774,1487 size=700x282
2026-12-01 15:28:15 UTC  CROP  P08 P08_c02.jpg scan_box=779,1378,1265,1488 size=700x158
2026-12-01 15:28:15 UTC  CROP  P08 P08_c03.jpg scan_box=1361,1379,1527,1449 size=700x295
2026-12-01 15:28:16 UTC  CROP  P09 P09_c01.jpg scan_box=320,1539,792,1623 size=700x125
2026-12-01 15:28:31 UTC  CROP  P09 P09_c02.jpg scan_box=783,1529,1067,1627 size=700x242
2026-12-01 15:28:31 UTC  CROP  P09 P09_c03.jpg scan_box=1111,1491,1559,1658 size=700x261
2026-12-01 15:28:31 UTC  CROP  P10 P10_c01.jpg scan_box=314,1701,759,1782 size=700x127
2026-12-01 15:28:31 UTC  CROP  P10 P10_c02.jpg scan_box=781,1700,1082,1786 size=700x200
2026-12-01 15:28:31 UTC  CROP  P10 P10_c03.jpg scan_box=1082,1680,1394,1751 size=700x159
2026-12-01 15:28:31 UTC  CROP  P11 P11_c01.jpg scan_box=615,1904,884,1982 size=700x203
2026-12-01 15:28:31 UTC  CROP  P11 P11_c02.jpg scan_box=1176,1867,1600,1961 size=700x155
2026-12-01 15:28:31 UTC  CROP  P12 P12_c01.jpg scan_box=35,2216,188,2344 size=700x586 on=page.jpg
2026-12-01 15:28:31 UTC  CROP  P12 P12_c02.jpg scan_box=1424,1836,1632,1989 size=700x515 on=page.jpg
2026-12-01 15:28:31 UTC  CROP  P12 P12_c03.jpg scan_box=1233,559,1640,747 size=700x323 on=page.jpg
2026-12-01 15:29:12 UTC  CROP  P10 P10_c04.jpg scan_box=884,1711,932,1762 size=659x700
2026-12-01 15:29:12 UTC  CROP  P04 P04_c06.jpg scan_box=1459,496,1560,599 size=686x700
2026-12-01 15:29:12 UTC  CROP  P09 P09_c04.jpg scan_box=309,1549,464,1612 size=700x285
2026-12-01 15:29:14 UTC  READINGS  places=11 letters=19 seen_sha256=9ea44652f299bd5eeb7e72f4b3bc11138be395addc55426f3ceb3382bc70130e
2026-12-01 15:31:23 UTC  APPLY  places=11 changed=5 page_sha256=b6a0ec8c03be7644fdbe19aae47e6f44d6da1a707b9ca08b064567265c1e3a60 answers_sha256=53e51c146e98134b54595e483ea30be2f7291b3e864495aa3fc4ab22f00cdcc0 unknown_commands=0
2026-12-01 15:31:24 UTC  DONE  all conditions hold
2026-12-01 15:33:46 UTC  DONE  all conditions hold
```
