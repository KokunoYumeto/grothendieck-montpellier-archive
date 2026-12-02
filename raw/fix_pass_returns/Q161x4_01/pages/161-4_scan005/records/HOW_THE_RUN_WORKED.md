# How the run worked: Q161x4_01_161-4_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_01_161-4_005

Page: cote 161-4, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 64 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 62 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

64 places listed.

| by choice | places |
|---|---|
| a letter | 37 |
| mine | 9 |
| open | 18 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 3 |
| SENSE | 7 |
| SKELETON | 20 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 43 |
| low | 8 |
| medium | 13 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 30 |
| kept, on a close-up | 30 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:18:50 UTC  PLACES  places=64 pictures=8 his=0 placed_by_map=72
2026-12-02 08:19:23 UTC  CROP  P01 P01_c01.jpg scan_box=591,18,754,63 size=700x193
2026-12-02 08:19:23 UTC  CROP  P03 P03_c01.jpg scan_box=330,189,616,262 size=700x179
2026-12-02 08:19:23 UTC  CROP  P04 P04_c01.jpg scan_box=1285,199,1403,251 size=700x308
2026-12-02 08:19:23 UTC  CROP  P06 P06_c01.jpg scan_box=785,265,1042,329 size=700x174
2026-12-02 08:19:23 UTC  CROP  P08 P08_c01.jpg scan_box=150,347,391,428 size=700x235
2026-12-02 08:19:24 UTC  CROP  P09 P09_c01.jpg scan_box=295,357,465,424 size=700x276
2026-12-02 08:19:24 UTC  CROP  P10 P10_c01.jpg scan_box=623,323,1074,389 size=700x102
2026-12-02 08:19:24 UTC  CROP  P11 P11_c01.jpg scan_box=1080,310,1263,399 size=700x340
2026-12-02 08:19:24 UTC  CROP  P12 P12_c01.jpg scan_box=1341,343,1640,418 size=700x176
2026-12-02 08:19:24 UTC  CROP  P13 P13_c01.jpg scan_box=1124,407,1215,470 size=700x485
2026-12-02 08:19:24 UTC  CROP  P15 P15_c01.jpg scan_box=10,475,355,689 size=700x434
2026-12-02 08:19:25 UTC  CROP  P16 P16_c01.jpg scan_box=513,462,1054,527 size=700x84
2026-12-02 08:19:25 UTC  CROP  P17 P17_c01.jpg scan_box=1077,488,1196,557 size=700x406
2026-12-02 08:19:25 UTC  CROP  P18 P18_c01.jpg scan_box=1249,504,1377,560 size=700x306
2026-12-02 08:19:25 UTC  CROP  P20 P20_c01.jpg scan_box=787,565,965,639 size=700x291
2026-12-02 08:19:25 UTC  CROP  P21 P21_c01.jpg scan_box=763,619,870,716 size=700x635
2026-12-02 08:19:25 UTC  CROP  P23 P23_c01.jpg scan_box=558,715,962,805 size=700x156
2026-12-02 08:19:25 UTC  CROP  P25 P25_c01.jpg scan_box=1325,712,1460,785 size=700x379
2026-12-02 08:19:26 UTC  CROP  P27 P27_c01.jpg scan_box=470,792,672,870 size=700x270
2026-12-02 08:19:26 UTC  CROP  P28 P28_c01.jpg scan_box=1101,792,1161,864 size=583x700
2026-12-02 08:19:26 UTC  CROP  P29 P29_c01.jpg scan_box=337,869,405,940 size=670x700
2026-12-02 08:19:26 UTC  CROP  P30 P30_c01.jpg scan_box=799,875,1028,938 size=700x193
2026-12-02 08:19:26 UTC  CROP  P31 P31_c01.jpg scan_box=541,978,602,1025 size=700x539
2026-12-02 08:19:26 UTC  CROP  P32 P32_c01.jpg scan_box=856,964,991,1023 size=700x306
2026-12-02 08:19:27 UTC  CROP  P33 P33_c01.jpg scan_box=855,1007,1255,1096 size=700x156
2026-12-02 08:19:27 UTC  CROP  P35 P35_c01.jpg scan_box=335,1167,916,1251 size=700x101
2026-12-02 08:19:27 UTC  CROP  P36 P36_c01.jpg scan_box=463,1236,717,1303 size=700x185
2026-12-02 08:19:27 UTC  CROP  P37 P37_c01.jpg scan_box=787,1227,1028,1296 size=700x200
2026-12-02 08:19:27 UTC  CROP  P38 P38_c01.jpg scan_box=1061,1219,1298,1288 size=700x204
2026-12-02 08:19:27 UTC  CROP  P39 P39_c01.jpg scan_box=1506,1153,1707,1256 size=700x359
2026-12-02 08:19:27 UTC  CROP  P40 P40_c01.jpg scan_box=331,1300,890,1370 size=700x88
2026-12-02 08:19:28 UTC  CROP  P42 P42_c01.jpg scan_box=945,1328,1224,1394 size=700x166
2026-12-02 08:19:28 UTC  CROP  P43 P43_c01.jpg scan_box=1225,1339,1299,1394 size=700x520
2026-12-02 08:19:28 UTC  CROP  P46 P46_c01.jpg scan_box=872,1409,950,1462 size=700x476
2026-12-02 08:19:28 UTC  CROP  P48 P48_c01.jpg scan_box=109,1371,326,1538 size=700x539
2026-12-02 08:19:28 UTC  CROP  P49 P49_c01.jpg scan_box=120,1554,321,1666 size=700x390
2026-12-02 08:20:55 UTC  CROP  P52 P52_c01.jpg scan_box=791,1456,949,1524 size=700x301
2026-12-02 08:20:55 UTC  CROP  P53 P53_c01.jpg scan_box=973,1466,1041,1522 size=700x576
2026-12-02 08:20:55 UTC  CROP  P57 P57_c01.jpg scan_box=1076,1519,1637,1591 size=700x90
2026-12-02 08:20:56 UTC  CROP  P59 P59_c01.jpg scan_box=1180,1631,1421,1685 size=700x157
2026-12-02 08:20:56 UTC  CROP  P60 P60_c01.jpg scan_box=777,1730,1290,1797 size=700x91
2026-12-02 08:20:56 UTC  CROP  P61 P61_c01.jpg scan_box=1292,1709,1670,1861 size=700x281
2026-12-02 08:20:56 UTC  CROP  P62 P62_c01.jpg scan_box=97,1724,469,1798 size=700x139
2026-12-02 08:20:56 UTC  CROP  P63 P63_c01.jpg scan_box=201,1783,310,1846 size=700x405
2026-12-02 08:20:56 UTC  CROP  P64 P64_c01.jpg scan_box=361,1841,546,1881 size=700x151 on=G08
2026-12-02 08:20:57 UTC  CROP  P65 P65_c01.jpg scan_box=1125,1817,1311,1864 size=700x177
2026-12-02 08:20:57 UTC  CROP  P66 P66_c01.jpg scan_box=96,1866,315,1921 size=700x176
2026-12-02 08:20:57 UTC  CROP  P67 P67_c01.jpg scan_box=289,1877,390,1921 size=700x305
2026-12-02 08:20:57 UTC  CROP  P68 P68_c01.jpg scan_box=380,1866,642,1914 size=700x128
2026-12-02 08:20:57 UTC  CROP  P69 P69_c01.jpg scan_box=134,1904,311,1951 size=700x186
2026-12-02 08:20:57 UTC  CROP  P71 P71_c01.jpg scan_box=478,2087,653,2142 size=700x220
2026-12-02 08:20:57 UTC  CROP  P72 P72_c01.jpg scan_box=1505,2052,1654,2144 size=700x432
2026-12-02 08:20:58 UTC  CROP  P73 P73_c01.jpg scan_box=29,24,233,224 size=700x686 on=G01
2026-12-02 08:20:58 UTC  CROP  P74 P74_c01.jpg scan_box=1375,889,1712,1070 size=700x376 on=G03
2026-12-02 08:20:58 UTC  CROP  P75 P75_c01.jpg scan_box=112,1049,372,1211 size=700x436 on=G04
2026-12-02 08:20:58 UTC  CROP  P76 P76_c01.jpg scan_box=327,1479,503,1643 size=700x652 on=G05
2026-12-02 08:20:58 UTC  CROP  P11 P11_c02.jpg scan_box=1230,316,1554,376 size=700x130 on=G01
2026-12-02 08:20:58 UTC  CROP  P40 P40_c02.jpg scan_box=1532,1232,1701,1290 size=700x240 on=G05
2026-12-02 08:20:59 UTC  CROP  P24 P24_c01.jpg scan_box=959,727,1283,801 size=700x160 on=G02
2026-12-02 08:20:59 UTC  CROP  P57 P57_c02.jpg scan_box=485,1596,1018,1645 size=700x64 on=G06
2026-12-02 08:20:59 UTC  CROP  P62 P62_c02.jpg scan_box=284,1718,478,1769 size=700x184 on=G07
2026-12-02 08:20:59 UTC  CROP  P63 P63_c02.jpg scan_box=108,1803,416,1844 size=700x93 on=G07
2026-12-02 08:22:50 UTC  READINGS  places=64 letters=124 seen_sha256=ead5fecd5fddcfbb1d53a11107f0de0971adad22e6b4bdf544194a5e05b2e437
2026-12-02 08:23:35 UTC  CROP  X01 X01_c01.jpg scan_box=1351,312,1570,381 size=700x221 on=G01
2026-12-02 08:23:35 UTC  CROP  P23 P23_c02.jpg scan_box=632,732,720,791 size=700x469 on=G02
2026-12-02 08:23:35 UTC  CROP  P63 P63_c03.jpg scan_box=282,1765,361,1812 size=700x416 on=G08
2026-12-02 08:23:35 UTC  CROP  P65 P65_c02.jpg scan_box=1229,1822,1417,1875 size=700x197 on=G07
2026-12-02 08:23:36 UTC  CROP  P11 P11_c03.jpg scan_box=1154,313,1349,380 size=700x241 on=G01
2026-12-02 08:23:36 UTC  CROP  P75 P75_c02.jpg scan_box=15,1056,393,1269 size=700x394 on=page.jpg
2026-12-02 08:23:36 UTC  CROP  P59 P59_c02.jpg scan_box=1102,1623,1457,1693 size=700x138 on=G06
2026-12-02 08:23:36 UTC  CROP  P41 P41_c01.jpg scan_box=604,1333,829,1413 size=700x249 on=G05
2026-12-02 08:24:56 UTC  CROP  P37 P37_c02.jpg scan_box=707,1223,1033,1301 size=700x167 on=G05
2026-12-02 08:24:56 UTC  CROP  X02 X02_c01.jpg scan_box=1235,1819,1421,1872 size=700x199 on=G07
2026-12-02 08:27:31 UTC  APPLY  places=64 changed=30 page_sha256=0017acc767fc2a6b2f0057a48c8af201855505b97ae21b62554082cdb34681f6 answers_sha256=4ede5dcd6307a4562e7b0c0cef78d42cd8594129fe035bbd7fec158f3befc988 unknown_commands=0
2026-12-02 08:27:31 UTC  DONE  all conditions hold
2026-12-02 08:45:51 UTC  APPLY  places=64 changed=30 page_sha256=0017acc767fc2a6b2f0057a48c8af201855505b97ae21b62554082cdb34681f6 answers_sha256=23007c6955b677ee587bc14d21a69f21faabf78f59ccb2143d5a675e4706ee78 unknown_commands=0
2026-12-02 08:45:51 UTC  DONE  all conditions hold
2026-12-02 08:47:26 UTC  DONE  all conditions hold
```
