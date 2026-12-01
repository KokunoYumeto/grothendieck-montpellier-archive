# How the run worked: FIXA41_79_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_122

Page: cote 79, scan 122. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:39:15 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=19
2026-12-01 15:39:48 UTC  CROP  P01 P01_c01.jpg scan_box=234,42,359,149 size=700x599 on=G01
2026-12-01 15:39:48 UTC  CROP  P01 P01_c02.jpg scan_box=357,35,602,149 size=700x326 on=G01
2026-12-01 15:39:48 UTC  CROP  P01 P01_c03.jpg scan_box=745,37,1005,146 size=700x293 on=G01
2026-12-01 15:39:48 UTC  CROP  P01 P01_c04.jpg scan_box=992,42,1132,141 size=700x495 on=G01
2026-12-01 15:39:48 UTC  CROP  P01 P01_c05.jpg scan_box=1154,36,1444,148 size=700x270 on=G01
2026-12-01 15:39:48 UTC  CROP  P03 P03_c01.jpg scan_box=683,235,897,332 size=700x317 on=G02
2026-12-01 15:39:48 UTC  CROP  P04 P04_c01.jpg scan_box=1032,242,1219,324 size=700x307 on=G02
2026-12-01 15:39:48 UTC  CROP  P05 P05_c01.jpg scan_box=941,308,1211,417 size=700x283 on=G02
2026-12-01 15:39:48 UTC  CROP  P06 P06_c01.jpg scan_box=1549,328,1636,418 size=677x700 on=G02
2026-12-01 15:39:48 UTC  CROP  P07 P07_c01.jpg scan_box=642,444,802,523 size=700x346 on=G02
2026-12-01 15:39:48 UTC  CROP  P08 P08_c01.jpg scan_box=1138,423,1237,506 size=700x587 on=G02
2026-12-01 15:39:48 UTC  CROP  P09 P09_c01.jpg scan_box=469,574,563,657 size=700x618 on=G02
2026-12-01 15:39:48 UTC  CROP  P10 P10_c01.jpg scan_box=1091,531,1203,622 size=700x569 on=G02
2026-12-01 15:39:48 UTC  CROP  P11 P11_c01.jpg scan_box=1284,536,1634,620 size=700x168 on=G02
2026-12-01 15:39:48 UTC  CROP  P12 P12_c01.jpg scan_box=495,682,607,768 size=700x538 on=G03
2026-12-01 15:39:48 UTC  CROP  P13 P13_c01.jpg scan_box=796,640,946,761 size=700x565 on=G03
2026-12-01 15:39:48 UTC  CROP  P14 P14_c01.jpg scan_box=423,806,552,875 size=700x374 on=G03
2026-12-01 15:39:48 UTC  CROP  P16 P16_c01.jpg scan_box=280,1297,610,1411 size=700x242 on=G04
2026-12-01 15:39:48 UTC  CROP  P17 P17_c01.jpg scan_box=1023,1176,1255,1344 size=700x507 on=G04
2026-12-01 15:39:48 UTC  CROP  P18 P18_c01.jpg scan_box=288,1400,756,1564 size=700x245 on=G04
2026-12-01 15:40:20 UTC  CROP  P19 P19_c01.jpg scan_box=205,1657,364,1766 size=700x480 on=G04
2026-12-01 15:40:20 UTC  CROP  P19 P19_c02.jpg scan_box=575,1627,731,1751 size=700x556 on=G04
2026-12-01 15:40:20 UTC  CROP  P19 P19_c03.jpg scan_box=740,1598,1556,1791 size=700x166 on=G04
2026-12-01 15:40:20 UTC  CROP  P19 P19_c04.jpg scan_box=738,1758,1043,1871 size=700x259 on=G04
2026-12-01 15:40:20 UTC  CROP  P19 P19_c05.jpg scan_box=1071,1749,1305,1866 size=700x350 on=G04
2026-12-01 15:40:20 UTC  CROP  P20 P20_c01.jpg scan_box=270,1997,432,2087 size=700x389 on=G05
2026-12-01 15:40:20 UTC  CROP  P20 P20_c02.jpg scan_box=577,1964,1195,2083 size=700x135 on=G05
2026-12-01 15:40:20 UTC  CROP  P20 P20_c03.jpg scan_box=1162,1920,1392,2037 size=700x356 on=G05
2026-12-01 15:40:20 UTC  CROP  P21 P21_c01.jpg scan_box=1432,2054,1594,2168 size=700x493 on=G05
2026-12-01 15:40:20 UTC  CROP  P22 P22_c01.jpg scan_box=13,1203,403,1639 size=626x700 on=G04
2026-12-01 15:40:20 UTC  CROP  P03 P03_c02.jpg scan_box=682,241,799,324 size=700x497 on=G02
2026-12-01 15:40:20 UTC  CROP  P19 P19_c06.jpg scan_box=738,1751,878,1875 size=700x620 on=G04
2026-12-01 15:40:20 UTC  CROP  P01 P01_c06.jpg scan_box=578,64,703,130 size=700x370 on=G01
2026-12-01 15:40:20 UTC  CROP  P06 P06_c02.jpg scan_box=1527,321,1643,427 size=700x640 on=G02
2026-12-01 15:41:16 UTC  READINGS  places=20 letters=31 seen_sha256=e844405e564274198f9dd8c601919f6219da63cb563253e4102863e9f74a83eb
2026-12-01 15:42:02 UTC  CROP  P07 P07_c02.jpg scan_box=641,439,813,525 size=700x350 on=G02
2026-12-01 15:42:02 UTC  CROP  P11 P11_c02.jpg scan_box=1283,531,1619,625 size=700x196 on=G02
2026-12-01 15:42:02 UTC  CROP  P17 P17_c02.jpg scan_box=1027,1211,1162,1325 size=700x591 on=G04
2026-12-01 15:42:02 UTC  CROP  P18 P18_c02.jpg scan_box=265,1410,727,1561 size=700x229 on=G04
2026-12-01 15:42:02 UTC  CROP  P19 P19_c07.jpg scan_box=781,1761,1049,1869 size=700x282 on=G04
2026-12-01 15:42:02 UTC  CROP  P19 P19_c08.jpg scan_box=1045,1742,1250,1866 size=700x423 on=G04
2026-12-01 15:42:02 UTC  CROP  P22 P22_c02.jpg scan_box=13,1371,349,1626 size=700x531 on=G04
2026-12-01 15:42:02 UTC  CROP  P01 P01_c07.jpg scan_box=476,40,611,143 size=700x534 on=G01
2026-12-01 15:43:09 UTC  APPLY  places=20 changed=6 page_sha256=3c1f2801326a749d3d496a6af804056e171a7ca6f89df5985e95c7b08578765a answers_sha256=01861e0bf601c665762f9a8c614b06e10462f5eb213f9354e4b849b314ca0630 unknown_commands=0
2026-12-01 15:43:42 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
```
