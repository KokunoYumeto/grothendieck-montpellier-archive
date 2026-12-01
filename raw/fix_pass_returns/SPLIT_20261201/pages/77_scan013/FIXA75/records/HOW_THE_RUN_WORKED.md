# How the run worked: FIXA75_77_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA75_77_013

Page: cote 77, scan 13. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:39:11 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=13
2026-12-01 15:40:12 UTC  CROP  P01 P01_c01.jpg scan_box=963,134,1350,240 size=700x192
2026-12-01 15:40:12 UTC  CROP  P02 P02_c01.jpg scan_box=550,237,1160,332 size=700x109
2026-12-01 15:40:12 UTC  CROP  P02 P02_c02.jpg scan_box=602,284,787,368 size=700x318
2026-12-01 15:40:12 UTC  CROP  P02 P02_c03.jpg scan_box=804,283,1047,388 size=700x302
2026-12-01 15:40:12 UTC  CROP  P02 P02_c04.jpg scan_box=604,347,791,441 size=700x352
2026-12-01 15:40:12 UTC  CROP  P02 P02_c05.jpg scan_box=807,357,1056,466 size=700x306
2026-12-01 15:40:12 UTC  CROP  P02 P02_c06.jpg scan_box=611,403,795,519 size=700x441
2026-12-01 15:40:12 UTC  CROP  P02 P02_c07.jpg scan_box=810,438,1070,539 size=700x272
2026-12-01 15:40:12 UTC  CROP  P02 P02_c08.jpg scan_box=613,507,803,616 size=700x402
2026-12-01 15:40:12 UTC  CROP  P02 P02_c09.jpg scan_box=802,519,1065,625 size=700x282
2026-12-01 15:40:13 UTC  CROP  P03 P03_c01.jpg scan_box=939,580,1511,715 size=700x165
2026-12-01 15:40:13 UTC  CROP  P05 P05_c01.jpg scan_box=1226,733,1406,820 size=700x338
2026-12-01 15:40:13 UTC  CROP  P07 P07_c01.jpg scan_box=556,1050,1180,1197 size=700x165
2026-12-01 15:40:13 UTC  CROP  P07 P07_c02.jpg scan_box=628,1115,1107,1207 size=700x134
2026-12-01 15:40:13 UTC  CROP  P07 P07_c03.jpg scan_box=618,1172,1133,1289 size=700x159
2026-12-01 15:40:13 UTC  CROP  P07 P07_c04.jpg scan_box=622,1239,1146,1355 size=700x155
2026-12-01 15:40:13 UTC  CROP  P07 P07_c05.jpg scan_box=627,1307,1152,1443 size=700x181
2026-12-01 15:40:13 UTC  CROP  P07 P07_c06.jpg scan_box=1246,1167,1580,1304 size=700x287
2026-12-01 15:40:13 UTC  CROP  P07 P07_c07.jpg scan_box=1362,1300,1677,1432 size=700x293
2026-12-01 15:40:13 UTC  CROP  P07 P07_c08.jpg scan_box=1359,1283,1671,1459 size=700x395 on=page.jpg
2026-12-01 15:40:13 UTC  CROP  P10 P10_c01.jpg scan_box=769,1655,956,1733 size=700x292
2026-12-01 15:40:13 UTC  CROP  P11 P11_c01.jpg scan_box=1083,1656,1278,1743 size=700x312
2026-12-01 15:40:13 UTC  CROP  P12 P12_c01.jpg scan_box=1411,1651,1607,1748 size=700x346
2026-12-01 15:40:13 UTC  CROP  P13 P13_c01.jpg scan_box=373,1707,943,1786 size=700x97
2026-12-01 15:40:13 UTC  CROP  P13 P13_c02.jpg scan_box=928,1705,1657,1794 size=700x85
2026-12-01 15:40:13 UTC  CROP  P14 P14_c01.jpg scan_box=623,1782,1081,1940 size=700x241
2026-12-01 15:40:13 UTC  CROP  P14 P14_c02.jpg scan_box=1116,1771,1405,1897 size=700x305
2026-12-01 15:40:13 UTC  CROP  P15 P15_c01.jpg scan_box=264,1867,743,1968 size=700x148
2026-12-01 15:40:13 UTC  CROP  P16 P16_c01.jpg scan_box=304,1997,628,2181 size=700x398
2026-12-01 15:40:13 UTC  CROP  P16 P16_c02.jpg scan_box=671,2004,1030,2127 size=700x240
2026-12-01 15:40:13 UTC  CROP  P16 P16_c03.jpg scan_box=1018,2009,1298,2134 size=700x312
2026-12-01 15:40:13 UTC  CROP  P17 P17_c01.jpg scan_box=299,2172,620,2304 size=700x288
2026-12-01 15:40:13 UTC  CROP  P17 P17_c02.jpg scan_box=604,2169,869,2302 size=700x351
2026-12-01 15:40:13 UTC  CROP  P17 P17_c03.jpg scan_box=872,2171,1225,2278 size=700x212
2026-12-01 15:40:13 UTC  CROP  P18 P18_c01.jpg scan_box=15,1183,431,1619 size=668x700 on=page.jpg
2026-12-01 15:41:30 UTC  CROP  P07 P07_c09.jpg scan_box=936,1108,1061,1197 size=700x498
2026-12-01 15:41:30 UTC  CROP  P13 P13_c03.jpg scan_box=759,1708,968,1780 size=700x241
2026-12-01 15:41:30 UTC  CROP  P13 P13_c04.jpg scan_box=965,1708,1483,1793 size=700x115
2026-12-01 15:41:31 UTC  CROP  P15 P15_c02.jpg scan_box=264,1867,754,1956 size=700x127
2026-12-01 15:41:31 UTC  CROP  P03 P03_c02.jpg scan_box=939,604,1524,717 size=700x135
2026-12-01 15:41:31 UTC  CROP  P18 P18_c02.jpg scan_box=701,2264,1639,2352 size=700x66 on=page.jpg
2026-12-01 15:42:39 UTC  READINGS  places=14 letters=23 seen_sha256=5884a0510799132d0165d8e1b63effe8f7edf1299afdea210909e6c8a39558d0
2026-12-01 15:44:14 UTC  CROP  P17 P17_c04.jpg scan_box=731,2172,1205,2288 size=700x171
2026-12-01 15:46:21 UTC  APPLY  places=14 changed=6 page_sha256=a593fadce5f47628cfb922495d1894e3a2891a1fb307ed4f8f217db08e631ee8 answers_sha256=c9458bbee0af4117ce5be9062e8a4001f1a1e46772565f1a0299eccf3098629d unknown_commands=0
2026-12-01 15:46:22 UTC  DONE  all conditions hold
2026-12-01 15:48:20 UTC  DONE  all conditions hold
```
