# How the run worked: FIXA82_77_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA82_77_092

Page: cote 77, scan 92. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:31:16 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=16
2026-12-01 15:31:32 UTC  CROP  P02 P02_c01.jpg scan_box=617,38,919,126 size=700x204 on=G01
2026-12-01 15:31:32 UTC  CROP  P03 P03_c01.jpg scan_box=559,210,861,347 size=700x318 on=G01
2026-12-01 15:31:32 UTC  CROP  P03 P03_c02.jpg scan_box=853,217,1070,366 size=700x481 on=G01
2026-12-01 15:31:32 UTC  CROP  P03 P03_c03.jpg scan_box=861,356,1162,453 size=700x226 on=G01
2026-12-01 15:31:32 UTC  CROP  P04 P04_c01.jpg scan_box=600,516,972,635 size=700x224 on=G01
2026-12-01 15:31:32 UTC  CROP  P04 P04_c02.jpg scan_box=921,518,1376,651 size=700x205 on=G01
2026-12-01 15:31:32 UTC  CROP  P06 P06_c01.jpg scan_box=498,679,1028,788 size=700x144 on=G02
2026-12-01 15:31:32 UTC  CROP  P06 P06_c02.jpg scan_box=1030,634,1649,773 size=700x157 on=G02
2026-12-01 15:31:32 UTC  CROP  P06 P06_c03.jpg scan_box=229,784,767,878 size=700x122 on=G02
2026-12-01 15:31:32 UTC  CROP  P07 P07_c01.jpg scan_box=585,846,1103,963 size=700x158 on=G02
2026-12-01 15:31:32 UTC  CROP  P07 P07_c02.jpg scan_box=658,960,1015,1085 size=700x245 on=G02
2026-12-01 15:31:32 UTC  CROP  P07 P07_c03.jpg scan_box=1076,960,1629,1088 size=700x162 on=G02
2026-12-01 15:31:32 UTC  CROP  P08 P08_c01.jpg scan_box=373,1071,490,1181 size=700x658 on=G02
2026-12-01 15:31:32 UTC  CROP  P09 P09_c01.jpg scan_box=1321,1639,1537,1763 size=700x402 on=G03
2026-12-01 15:31:32 UTC  CROP  P10 P10_c01.jpg scan_box=1473,1066,1659,1200 size=700x504 on=G03
2026-12-01 15:31:32 UTC  CROP  P11 P11_c01.jpg scan_box=234,1302,441,1447 size=700x490 on=G03
2026-12-01 15:31:32 UTC  CROP  P11 P11_c02.jpg scan_box=424,1304,1071,1447 size=700x155 on=G03
2026-12-01 15:31:32 UTC  CROP  P14 P14_c01.jpg scan_box=1047,1386,1235,1523 size=700x510 on=G03
2026-12-01 15:31:32 UTC  CROP  P16 P16_c01.jpg scan_box=255,1559,453,1675 size=700x410 on=G03
2026-12-01 15:31:32 UTC  CROP  P17 P17_c01.jpg scan_box=798,1524,975,1630 size=700x419 on=G03
2026-12-01 15:32:40 UTC  CROP  P03 P03_c04.jpg scan_box=634,235,729,329 size=700x693 on=G01
2026-12-01 15:32:40 UTC  CROP  P04 P04_c03.jpg scan_box=914,515,1017,613 size=700x666 on=G01
2026-12-01 15:32:40 UTC  CROP  P04 P04_c04.jpg scan_box=1160,533,1345,639 size=700x401 on=G01
2026-12-01 15:32:40 UTC  CROP  P06 P06_c04.jpg scan_box=1172,627,1475,736 size=700x252 on=G02
2026-12-01 15:32:40 UTC  CROP  P09 P09_c02.jpg scan_box=1328,1078,1532,1184 size=700x364 on=G03
2026-12-01 15:32:41 UTC  CROP  P10 P10_c02.jpg scan_box=1448,1049,1680,1197 size=700x447 on=page.jpg
2026-12-01 15:32:41 UTC  CROP  P11 P11_c03.jpg scan_box=805,1311,969,1436 size=700x534 on=G03
2026-12-01 15:32:41 UTC  CROP  P18 P18_c01.jpg scan_box=1446,1489,1659,1632 size=700x470 on=G04
2026-12-01 15:32:41 UTC  CROP  P18 P18_c02.jpg scan_box=243,1690,405,1807 size=700x506 on=G04
2026-12-01 15:32:41 UTC  CROP  P18 P18_c03.jpg scan_box=403,1690,604,1814 size=700x432 on=G04
2026-12-01 15:32:41 UTC  CROP  P20 P20_c01.jpg scan_box=629,1785,890,1936 size=700x405 on=G04
2026-12-01 15:32:41 UTC  CROP  P20 P20_c02.jpg scan_box=877,1728,1124,1859 size=700x371 on=G04
2026-12-01 15:32:41 UTC  CROP  P21 P21_c01.jpg scan_box=1090,1801,1577,1895 size=700x135 on=G04
2026-12-01 15:32:41 UTC  CROP  P21 P21_c02.jpg scan_box=530,1930,787,2069 size=700x379 on=G04
2026-12-01 15:32:41 UTC  CROP  P21 P21_c03.jpg scan_box=949,1913,1374,2042 size=700x212 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c01.jpg scan_box=254,2128,645,2257 size=700x231 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c02.jpg scan_box=659,2089,1117,2201 size=700x171 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c03.jpg scan_box=1098,2072,1665,2198 size=700x156 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c04.jpg scan_box=243,2189,798,2329 size=700x177 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c05.jpg scan_box=745,2188,1217,2323 size=700x200 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c06.jpg scan_box=1212,2180,1637,2306 size=700x208 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c07.jpg scan_box=368,2269,892,2347 size=700x104 on=G04
2026-12-01 15:32:41 UTC  CROP  P22 P22_c08.jpg scan_box=877,2260,1568,2345 size=700x86 on=G04
2026-12-01 15:33:29 UTC  CROP  P22 P22_c09.jpg scan_box=502,2159,1125,2263 size=700x117 on=page.jpg
2026-12-01 15:33:30 UTC  CROP  P22 P22_c10.jpg scan_box=1125,2115,1664,2215 size=700x130 on=page.jpg
2026-12-01 15:33:30 UTC  CROP  P22 P22_c11.jpg scan_box=287,2283,946,2363 size=700x85 on=page.jpg
2026-12-01 15:33:30 UTC  CROP  P11 P11_c04.jpg scan_box=752,1309,1013,1441 size=700x354 on=G03
2026-12-01 15:33:30 UTC  CROP  P14 P14_c02.jpg scan_box=1117,1430,1212,1517 size=700x641 on=G03
2026-12-01 15:34:01 UTC  READINGS  places=16 letters=28 seen_sha256=45c2e4a9649b53a2bb6e13c13396f42a5a64666dee1e1fe6ff9253bfbf744540
2026-12-01 15:39:05 UTC  APPLY  places=16 changed=8 page_sha256=c734433df2231609d338c5697fefa19d6c092d3816d619b19124c5a6beaaba72 answers_sha256=8424829df3eb810ede1ecf347d1178ead6c403f14439a7c4874f3ec4123eeb45 unknown_commands=0
2026-12-01 15:39:05 UTC  DONE  all conditions hold
2026-12-01 15:39:23 UTC  DONE  all conditions hold
```
