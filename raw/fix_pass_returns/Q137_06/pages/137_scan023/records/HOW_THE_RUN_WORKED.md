# How the run worked: Q137_06_137_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_06_137_023

Page: cote 137, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 57 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 15 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 21 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 28 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:10:15 UTC  PLACES  places=47 pictures=6 his=0 placed_by_map=55
2026-12-03 14:12:10 UTC  CROP  P02 P02_c01.jpg scan_box=270,200,550,277 size=700x192
2026-12-03 14:12:10 UTC  CROP  P03 P03_c01.jpg scan_box=311,158,618,270 size=700x255
2026-12-03 14:12:10 UTC  CROP  P04 P04_c01.jpg scan_box=272,290,367,371 size=700x597
2026-12-03 14:12:10 UTC  CROP  P05 P05_c01.jpg scan_box=1037,243,1319,368 size=700x310
2026-12-03 14:12:11 UTC  CROP  P07 P07_c01.jpg scan_box=392,467,721,544 size=700x164 on=G02
2026-12-03 14:12:11 UTC  CROP  P08 P08_c01.jpg scan_box=995,534,1387,621 size=700x155 on=G02
2026-12-03 14:12:11 UTC  CROP  P09 P09_c01.jpg scan_box=265,615,869,726 size=700x129 on=G02
2026-12-03 14:12:11 UTC  CROP  P09 P09_c02.jpg scan_box=954,590,1393,718 size=700x204 on=G02
2026-12-03 14:12:11 UTC  CROP  P10 P10_c01.jpg scan_box=486,771,865,845 size=700x137 on=G03
2026-12-03 14:12:11 UTC  CROP  P11 P11_c01.jpg scan_box=1238,747,1493,840 size=700x255 on=G03
2026-12-03 14:12:12 UTC  CROP  P12 P12_c01.jpg scan_box=574,889,874,993 size=700x243 on=G03
2026-12-03 14:12:12 UTC  CROP  P12 P12_c02.jpg scan_box=894,883,1476,1027 size=700x173 on=G03
2026-12-03 14:12:12 UTC  CROP  P13 P13_c01.jpg scan_box=173,977,535,1195 size=700x422 on=G03
2026-12-03 14:12:12 UTC  CROP  P14 P14_c01.jpg scan_box=597,996,949,1086 size=700x179 on=G03
2026-12-03 14:12:12 UTC  CROP  P14 P14_c02.jpg scan_box=952,996,1443,1077 size=700x115 on=G03
2026-12-03 14:12:12 UTC  CROP  P15 P15_c01.jpg scan_box=935,1054,1429,1148 size=700x133 on=G03
2026-12-03 14:12:13 UTC  CROP  P16 P16_c01.jpg scan_box=252,1092,969,1177 size=700x83 on=G03
2026-12-03 14:12:13 UTC  CROP  P18 P18_c01.jpg scan_box=364,1217,938,1415 size=700x241 on=G04
2026-12-03 14:12:13 UTC  CROP  P19 P19_c01.jpg scan_box=491,1424,1067,1520 size=700x117 on=G05
2026-12-03 14:12:13 UTC  CROP  P19 P19_c02.jpg scan_box=1234,1389,1471,1519 size=700x384 on=G05
2026-12-03 14:12:13 UTC  CROP  P20 P20_c01.jpg scan_box=546,1518,1184,1620 size=700x112 on=G05
2026-12-03 14:12:14 UTC  CROP  P21 P21_c01.jpg scan_box=550,1610,1010,1714 size=700x158 on=G05
2026-12-03 14:12:14 UTC  CROP  P21 P21_c02.jpg scan_box=1165,1610,1523,1794 size=700x360 on=G05
2026-12-03 14:12:14 UTC  CROP  P22 P22_c01.jpg scan_box=572,1855,750,1941 size=700x338 on=G06
2026-12-03 14:12:14 UTC  CROP  P24 P24_c01.jpg scan_box=619,1915,825,1999 size=700x285 on=G06
2026-12-03 14:12:14 UTC  CROP  P29 P29_c01.jpg scan_box=922,2073,1470,2164 size=700x116 on=G06
2026-12-03 14:12:14 UTC  CROP  P30 P30_c01.jpg scan_box=391,2136,646,2204 size=700x187 on=G06
2026-12-03 14:12:55 UTC  CROP  P31 P31_c01.jpg scan_box=1961,27,2493,155 size=700x168 on=G01
2026-12-03 14:12:56 UTC  CROP  P31 P31_c02.jpg scan_box=1976,143,2594,306 size=700x185 on=G01
2026-12-03 14:12:56 UTC  CROP  P33 P33_c01.jpg scan_box=1949,437,2459,544 size=700x147 on=G02
2026-12-03 14:12:56 UTC  CROP  P33 P33_c02.jpg scan_box=2490,431,2917,552 size=700x198 on=G02
2026-12-03 14:12:56 UTC  CROP  P34 P34_c01.jpg scan_box=2028,580,2248,664 size=700x267 on=G02
2026-12-03 14:12:56 UTC  CROP  P35 P35_c01.jpg scan_box=2225,572,2553,654 size=700x175 on=G02
2026-12-03 14:12:56 UTC  CROP  P36 P36_c01.jpg scan_box=2061,679,2270,756 size=700x258 on=G02
2026-12-03 14:12:57 UTC  CROP  P37 P37_c01.jpg scan_box=2463,713,2923,807 size=700x143 on=page.jpg
2026-12-03 14:12:57 UTC  CROP  P38 P38_c01.jpg scan_box=1939,869,2571,973 size=700x115 on=G03
2026-12-03 14:12:57 UTC  CROP  P38 P38_c02.jpg scan_box=1944,968,2600,1091 size=700x131 on=G03
2026-12-03 14:12:57 UTC  CROP  P39 P39_c01.jpg scan_box=1835,1100,2091,1212 size=700x306 on=G03
2026-12-03 14:12:57 UTC  CROP  P40 P40_c01.jpg scan_box=1890,1149,2065,1229 size=700x320 on=G03
2026-12-03 14:12:58 UTC  CROP  P41 P41_c01.jpg scan_box=2456,1121,2939,1203 size=700x119 on=G03
2026-12-03 14:12:58 UTC  CROP  P42 P42_c01.jpg scan_box=1698,1233,1973,1308 size=700x191 on=G03
2026-12-03 14:12:58 UTC  CROP  P43 P43_c01.jpg scan_box=2383,1281,2891,1407 size=700x174 on=G04
2026-12-03 14:12:58 UTC  CROP  P44 P44_c01.jpg scan_box=1795,1386,2100,1489 size=700x236 on=G04
2026-12-03 14:12:59 UTC  CROP  P47 P47_c01.jpg scan_box=1833,1608,2365,1686 size=700x103 on=page.jpg
2026-12-03 14:12:59 UTC  CROP  P47 P47_c02.jpg scan_box=2125,1712,2755,1843 size=700x146
2026-12-03 14:12:59 UTC  CROP  P48 P48_c01.jpg scan_box=1822,1833,2337,1909 size=700x103
2026-12-03 14:12:59 UTC  CROP  P49 P49_c01.jpg scan_box=1827,1959,2100,2035 size=700x195
2026-12-03 14:13:00 UTC  CROP  P51 P51_c01.jpg scan_box=2140,2045,2551,2126 size=700x138
2026-12-03 14:13:00 UTC  CROP  P52 P52_c01.jpg scan_box=1816,2128,1990,2208 size=700x322
2026-12-03 14:13:00 UTC  CROP  P53 P53_c01.jpg scan_box=1910,2126,2085,2216 size=700x360
2026-12-03 14:13:00 UTC  CROP  P54 P54_c01.jpg scan_box=2628,2104,2778,2203 size=700x462
2026-12-03 14:13:00 UTC  CROP  P55 P55_c01.jpg scan_box=2703,2109,2919,2200 size=700x295
2026-12-03 14:13:00 UTC  CROP  P56 P56_c01.jpg scan_box=2437,258,2923,440 size=700x262 on=page.jpg
2026-12-03 14:13:01 UTC  CROP  P57 P57_c01.jpg scan_box=1502,1261,1905,1655 size=700x684 on=page.jpg
2026-12-03 14:13:01 UTC  CROP  P58 P58_c01.jpg scan_box=56,982,346,1231 size=700x601 on=page.jpg
2026-12-03 14:13:01 UTC  CROP  P59 P59_c01.jpg scan_box=1022,1660,1451,1867 size=700x338 on=page.jpg
2026-12-03 14:13:01 UTC  CROP  P21 P21_c03.jpg scan_box=969,1723,1461,1881 size=700x225 on=G06
2026-12-03 14:14:45 UTC  READINGS  places=47 letters=92 seen_sha256=df3cc745a887d678a16ea99217aaf0cfaa808968d4c07596bed7d0b7591d50c2
2026-12-03 14:15:37 UTC  CROP  P56 P56_c02.jpg scan_box=36,987,361,1210 size=700x480 on=page.jpg
2026-12-03 14:15:37 UTC  CROP  P58 P58_c02.jpg scan_box=2457,258,2949,502 size=700x347 on=page.jpg
2026-12-03 14:15:37 UTC  CROP  P59 P59_c02.jpg scan_box=1497,1184,1921,1665 size=617x700 on=page.jpg
2026-12-03 14:15:37 UTC  CROP  P44 P44_c02.jpg scan_box=2281,1374,2909,1463 size=700x99 on=G04
2026-12-03 14:22:13 UTC  APPLY  places=47 changed=28 page_sha256=8817e5f791e4e858fe809d6c9c977fc4c5a14945e74e3a81aae5a430fae57092 answers_sha256=38bfce94d90b5ab30fa0f90406d3d907ab6f36d797f582f0db5a957557cbe749 unknown_commands=0
2026-12-03 14:22:13 UTC  DONE  all conditions hold
2026-12-03 14:46:29 UTC  APPLY  places=47 changed=28 page_sha256=35e5102d36187c5b62d3a0ac178dce062d5ef3305a8c9a63a08b4e06c985e6f7 answers_sha256=6575e1b805db4c5c6c25195f4f19665a616cc8889369b0fbe3002a580bb61d3b unknown_commands=0
2026-12-03 14:46:29 UTC  DONE  all conditions hold
2026-12-03 14:50:21 UTC  DONE  all conditions hold
```
