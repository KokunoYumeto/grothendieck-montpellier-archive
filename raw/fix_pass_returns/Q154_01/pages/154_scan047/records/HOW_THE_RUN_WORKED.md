# How the run worked: Q154_01_154_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_01_154_047

Page: cote 154, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 08:54:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 57 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

57 places listed.

| by choice | places |
|---|---|
| a letter | 30 |
| mine | 14 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 18 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 15 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 43 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 36 |
| kept, on a close-up | 8 |
| kept, without a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:22 UTC  PLACES  places=57 pictures=5 his=0 placed_by_map=38
2026-12-02 08:24:36 UTC  CROP  P01 P01_c01.jpg scan_box=764,262,1441,340 size=700x81
2026-12-02 08:24:36 UTC  CROP  P21 P21_c01.jpg scan_box=252,1053,472,1128 size=700x239 on=G03
2026-12-02 08:24:36 UTC  CROP  P22 P22_c01.jpg scan_box=458,1049,663,1121 size=700x246 on=G03
2026-12-02 08:24:36 UTC  CROP  P23 P23_c01.jpg scan_box=355,1248,699,1328 size=700x163 on=G04
2026-12-02 08:24:37 UTC  CROP  P25 P25_c01.jpg scan_box=823,1470,928,1573 size=700x687 on=G04
2026-12-02 08:24:37 UTC  CROP  P28 P28_c01.jpg scan_box=1038,1600,1313,1694 size=700x239 on=G04
2026-12-02 08:24:37 UTC  CROP  P29 P29_c01.jpg scan_box=893,1653,1454,1767 size=700x142 on=G04
2026-12-02 08:24:37 UTC  CROP  P30 P30_c01.jpg scan_box=551,1815,807,1901 size=700x235 on=G04
2026-12-02 08:24:37 UTC  CROP  P31 P31_c01.jpg scan_box=565,1780,875,1890 size=700x248 on=G04
2026-12-02 08:24:37 UTC  CROP  P37 P37_c01.jpg scan_box=1786,710,2290,787 size=700x107 on=G02
2026-12-02 08:24:38 UTC  CROP  P39 P39_c01.jpg scan_box=2057,867,2307,946 size=700x221 on=G03
2026-12-02 08:24:38 UTC  CROP  P40 P40_c01.jpg scan_box=2329,872,2412,949 size=700x649 on=G03
2026-12-02 08:24:38 UTC  CROP  P41 P41_c01.jpg scan_box=2403,867,2736,954 size=700x183 on=G03
2026-12-02 08:24:38 UTC  CROP  P42 P42_c01.jpg scan_box=2194,956,2562,1034 size=700x148 on=G03
2026-12-02 08:24:38 UTC  CROP  P43 P43_c01.jpg scan_box=2212,1008,2586,1076 size=700x127 on=G03
2026-12-02 08:24:38 UTC  CROP  P44 P44_c01.jpg scan_box=2158,1468,2546,1590 size=700x220
2026-12-02 08:24:39 UTC  CROP  P45 P45_c01.jpg scan_box=2612,1485,2803,1584 size=700x363
2026-12-02 08:24:39 UTC  CROP  P46 P46_c01.jpg scan_box=2744,1560,2911,1665 size=700x440
2026-12-02 08:24:39 UTC  CROP  P47 P47_c01.jpg scan_box=2486,1721,2601,1799 size=700x475 on=G05
2026-12-02 08:24:39 UTC  CROP  P49 P49_c01.jpg scan_box=2622,1722,2731,1797 size=700x482 on=G05
2026-12-02 08:24:39 UTC  CROP  P50 P50_c01.jpg scan_box=2740,1723,2938,1799 size=700x269 on=G05
2026-12-02 08:24:39 UTC  CROP  P51 P51_c01.jpg scan_box=2327,1791,2533,1862 size=700x241 on=G05
2026-12-02 08:24:39 UTC  CROP  P52 P52_c01.jpg scan_box=2516,1855,2710,1927 size=700x260 on=G05
2026-12-02 08:24:40 UTC  CROP  P53 P53_c01.jpg scan_box=2377,1914,2618,1978 size=700x186
2026-12-02 08:24:40 UTC  CROP  P54 P54_c01.jpg scan_box=2225,1966,2520,2030 size=700x152
2026-12-02 08:24:40 UTC  CROP  P55 P55_c01.jpg scan_box=2472,1961,2665,2028 size=700x243
2026-12-02 08:24:40 UTC  CROP  P56 P56_c01.jpg scan_box=2672,1962,2910,2025 size=700x185
2026-12-02 08:24:40 UTC  CROP  P57 P57_c01.jpg scan_box=2126,2074,2372,2155 size=700x230
2026-12-02 08:24:40 UTC  CROP  P58 P58_c01.jpg scan_box=2411,2074,2681,2158 size=700x218
2026-12-02 08:24:40 UTC  CROP  P59 P59_c01.jpg scan_box=2202,2151,2487,2213 size=700x152
2026-12-02 08:25:18 UTC  CROP  P49 P49_c02.jpg scan_box=2730,1719,2803,1793 size=691x700 on=G05
2026-12-02 08:25:18 UTC  CROP  P51 P51_c02.jpg scan_box=2442,1784,2666,1855 size=700x222 on=G05
2026-12-02 08:25:18 UTC  CROP  P60 P60_c01.jpg scan_box=88,1132,346,1201 size=700x187 on=G03
2026-12-02 08:25:18 UTC  CROP  P61 P61_c01.jpg scan_box=854,1017,1588,1168 size=700x144 on=G03
2026-12-02 08:25:19 UTC  CROP  P61 P61_c02.jpg scan_box=1448,1269,2048,1645 size=700x439 on=G04
2026-12-02 08:25:19 UTC  CROP  P18 P18_c01.jpg scan_box=134,1071,475,1216 size=700x298 on=G03
2026-12-02 08:26:31 UTC  READINGS  places=57 letters=107 seen_sha256=6fe3e3adb75fe46281b913123622f5bf44b15cf671340bd61ff93bbdca0ed703
2026-12-02 08:33:16 UTC  CROP  P61 P61_c03.jpg scan_box=1303,1012,1813,1121 size=700x150 on=G03
2026-12-02 08:33:16 UTC  CROP  P35 P35_c01.jpg scan_box=1835,175,2349,263 size=700x120 on=G01
2026-12-02 08:33:16 UTC  CROP  P36 P36_c01.jpg scan_box=1644,344,2096,424 size=700x124 on=G01
2026-12-02 08:33:16 UTC  CROP  P38 P38_c01.jpg scan_box=2282,711,2662,791 size=700x147 on=G02
2026-12-02 08:33:17 UTC  CROP  P33 P33_c01.jpg scan_box=787,1873,1173,1982 size=700x198 on=G04
2026-12-02 08:33:17 UTC  CROP  P34 P34_c01.jpg scan_box=1034,1829,1331,1940 size=700x262 on=G04
2026-12-02 08:33:17 UTC  CROP  X01 X01_c01.jpg scan_box=175,1245,342,1353 size=700x453 on=G04
2026-12-02 08:33:17 UTC  CROP  X02 X02_c01.jpg scan_box=1782,710,1905,777 size=700x381 on=G02
2026-12-02 08:33:17 UTC  CROP  X03 X03_c01.jpg scan_box=2037,796,2261,885 size=700x278 on=G02
2026-12-02 08:33:17 UTC  CROP  X04 X04_c01.jpg scan_box=1940,2021,2804,2083 size=700x50 on=G05
2026-12-02 08:33:18 UTC  CROP  X05 X05_c01.jpg scan_box=666,1712,1521,1852 size=700x115 on=G04
2026-12-02 08:35:55 UTC  APPLY-STOPPED  row P42: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is '\deleted{\(K\) des arêtes}\inserted{sous-complexe \(K\) de}'.
2026-12-02 08:36:25 UTC  CROP  X06 X06_c01.jpg scan_box=1211,1808,1470,1917 size=700x295 on=G05
2026-12-02 08:36:26 UTC  APPLY  places=57 changed=36 page_sha256=e1070ce0184c0f583d2546dd4085344036b2fb5dc4a2fe9369434108df3b7017 answers_sha256=912258ecdf6334ab1363518b5bd25a790e067c89bdc29e52a946f77b94232ef0 unknown_commands=0
2026-12-02 08:36:26 UTC  DONE  all conditions hold
2026-12-02 08:54:47 UTC  DONE  all conditions hold
```
