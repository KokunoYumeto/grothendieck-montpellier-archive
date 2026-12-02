# How the run worked: Q131_02_131_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_02_131_016

Page: cote 131, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:07 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=35
2026-12-02 08:41:35 UTC  CROP  P01 P01_c01.jpg scan_box=410,64,500,136 size=700x560
2026-12-02 08:41:35 UTC  CROP  P02 P02_c01.jpg scan_box=1383,102,1616,155 size=700x159
2026-12-02 08:41:35 UTC  CROP  P04 P04_c01.jpg scan_box=339,225,424,306 size=700x667
2026-12-02 08:41:35 UTC  CROP  P08 P08_c01.jpg scan_box=1102,377,1281,433 size=700x219
2026-12-02 08:41:35 UTC  CROP  P10 P10_c01.jpg scan_box=1290,665,1633,774 size=700x222
2026-12-02 08:41:36 UTC  CROP  P11 P11_c01.jpg scan_box=340,842,561,959 size=700x371
2026-12-02 08:41:36 UTC  CROP  P12 P12_c01.jpg scan_box=716,948,795,1012 size=700x567
2026-12-02 08:41:36 UTC  CROP  P13 P13_c01.jpg scan_box=312,968,894,1052 size=700x101
2026-12-02 08:41:36 UTC  CROP  P15 P15_c01.jpg scan_box=593,1336,916,1448 size=700x243
2026-12-02 08:41:36 UTC  CROP  P16 P16_c01.jpg scan_box=405,1484,593,1615 size=700x488
2026-12-02 08:41:36 UTC  CROP  P17 P17_c01.jpg scan_box=823,1417,1128,1493 size=700x174
2026-12-02 08:41:37 UTC  CROP  P18 P18_c01.jpg scan_box=745,1472,814,1538 size=700x670
2026-12-02 08:41:37 UTC  CROP  P19 P19_c01.jpg scan_box=815,1536,1082,1611 size=700x197
2026-12-02 08:41:37 UTC  CROP  P20 P20_c01.jpg scan_box=1140,1542,1331,1606 size=700x235
2026-12-02 08:41:37 UTC  CROP  P21 P21_c01.jpg scan_box=750,1619,833,1696 size=700x649
2026-12-02 08:41:37 UTC  CROP  P22 P22_c01.jpg scan_box=1053,1608,1547,1678 size=700x99
2026-12-02 08:41:37 UTC  CROP  P23 P23_c01.jpg scan_box=1093,1668,1656,1727 size=700x73
2026-12-02 08:41:37 UTC  CROP  P24 P24_c01.jpg scan_box=1034,1733,1520,1796 size=700x91
2026-12-02 08:41:38 UTC  CROP  P25 P25_c01.jpg scan_box=1305,1718,1520,1767 size=700x160
2026-12-02 08:41:38 UTC  CROP  P26 P26_c01.jpg scan_box=887,1830,1219,1879 size=700x103
2026-12-02 08:41:38 UTC  CROP  P27 P27_c01.jpg scan_box=1328,1806,1395,1855 size=700x512
2026-12-02 08:41:38 UTC  CROP  P28 P28_c01.jpg scan_box=1473,1780,1608,1856 size=700x394
2026-12-02 08:41:38 UTC  CROP  P29 P29_c01.jpg scan_box=1002,1843,1230,1900 size=700x175
2026-12-02 08:41:38 UTC  CROP  P30 P30_c01.jpg scan_box=1133,1870,1225,1928 size=700x441
2026-12-02 08:41:38 UTC  CROP  P31 P31_c01.jpg scan_box=1441,1852,1667,1935 size=700x257
2026-12-02 08:41:39 UTC  CROP  P32 P32_c01.jpg scan_box=1028,1945,1121,2007 size=700x467
2026-12-02 08:41:39 UTC  CROP  P33 P33_c01.jpg scan_box=390,2070,573,2125 size=700x210
2026-12-02 08:41:39 UTC  CROP  P34 P34_c01.jpg scan_box=590,2060,832,2118 size=700x168
2026-12-02 08:41:39 UTC  CROP  P35 P35_c01.jpg scan_box=1348,2083,1538,2140 size=700x210
2026-12-02 08:41:39 UTC  CROP  P36 P36_c01.jpg scan_box=11,828,391,1266 size=607x700 on=page.jpg
2026-12-02 08:41:39 UTC  CROP  P37 P37_c01.jpg scan_box=19,1197,361,1513 size=700x647 on=page.jpg
2026-12-02 08:41:40 UTC  CROP  P38 P38_c01.jpg scan_box=20,1260,307,1543 size=700x690
2026-12-02 08:41:40 UTC  CROP  P39 P39_c01.jpg scan_box=5,1530,403,1865 size=700x589
2026-12-02 08:43:28 UTC  READINGS  places=35 letters=67 seen_sha256=18c488b9c835c409d519743510f67a51a627d0af01872feefe67f4b35a4275f6
2026-12-02 08:45:00 UTC  CROP  P17 P17_c02.jpg scan_box=861,1423,1330,1506 size=700x124 on=G04
2026-12-02 08:45:00 UTC  CROP  P36 P36_c02.jpg scan_box=53,1277,315,1517 size=700x641 on=page.jpg
2026-12-02 08:45:00 UTC  CROP  P37 P37_c02.jpg scan_box=407,1520,651,1633 size=700x324 on=G05
2026-12-02 08:45:00 UTC  CROP  P34 P34_c02.jpg scan_box=574,2058,955,2121 size=700x116 on=G06
2026-12-02 08:45:00 UTC  CROP  X01 X01_c01.jpg scan_box=1445,223,1651,295 size=700x245 on=G01
2026-12-02 08:45:01 UTC  CROP  X02 X02_c01.jpg scan_box=537,221,895,296 size=700x147 on=G01
2026-12-02 08:45:01 UTC  CROP  X03 X03_c01.jpg scan_box=625,1445,819,1507 size=700x224 on=G04
2026-12-02 08:48:13 UTC  APPLY  places=35 changed=21 page_sha256=7768b2516bdc704a2773646a75e2679dfbaa7a1af4498815f12072ccda3f5b80 answers_sha256=49e14ddef6c201ef89ef86d75ddc59aaeabbb5b7d5f30feab6c4bcb1480627ef unknown_commands=0
2026-12-02 08:48:13 UTC  DONE  all conditions hold
2026-12-02 09:00:15 UTC  APPLY  places=35 changed=21 page_sha256=7768b2516bdc704a2773646a75e2679dfbaa7a1af4498815f12072ccda3f5b80 answers_sha256=49e14ddef6c201ef89ef86d75ddc59aaeabbb5b7d5f30feab6c4bcb1480627ef unknown_commands=0
2026-12-02 09:00:15 UTC  DONE  all conditions hold
2026-12-02 09:01:54 UTC  APPLY  places=35 changed=21 page_sha256=7768b2516bdc704a2773646a75e2679dfbaa7a1af4498815f12072ccda3f5b80 answers_sha256=294e7dec5ed7f171215008e22d2b4bfced5caeae83f1297094fd4adc4b0896d7 unknown_commands=0
2026-12-02 09:01:55 UTC  DONE  all conditions hold
2026-12-02 09:05:03 UTC  DONE  all conditions hold
```
