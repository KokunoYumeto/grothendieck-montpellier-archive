# How the run worked: FIXA65_83_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_078

Page: cote 83, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:37 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=17
2026-12-01 15:10:02 UTC  CROP  P01 P01_c01.jpg scan_box=1013,15,1241,142 size=700x390
2026-12-01 15:10:02 UTC  CROP  P02 P02_c01.jpg scan_box=1212,55,1509,123 size=700x160
2026-12-01 15:10:02 UTC  CROP  P03 P03_c01.jpg scan_box=1090,105,1202,161 size=700x350
2026-12-01 15:10:02 UTC  CROP  P04 P04_c01.jpg scan_box=1168,99,1464,170 size=700x168
2026-12-01 15:10:02 UTC  CROP  P05 P05_c01.jpg scan_box=61,147,228,206 size=700x247
2026-12-01 15:10:02 UTC  CROP  P05 P05_c02.jpg scan_box=91,56,239,133 size=700x364
2026-12-01 15:10:02 UTC  CROP  P06 P06_c01.jpg scan_box=77,476,245,566 size=700x375
2026-12-01 15:10:02 UTC  CROP  P06 P06_c02.jpg scan_box=1174,172,1626,263 size=700x141
2026-12-01 15:10:02 UTC  CROP  P06 P06_c03.jpg scan_box=1343,227,1659,310 size=700x184
2026-12-01 15:10:02 UTC  CROP  P07 P07_c01.jpg scan_box=1171,459,1584,566 size=700x181
2026-12-01 15:10:02 UTC  CROP  P08 P08_c01.jpg scan_box=462,576,811,665 size=700x179
2026-12-01 15:10:02 UTC  CROP  P09 P09_c01.jpg scan_box=114,851,469,1073 size=700x438
2026-12-01 15:10:02 UTC  CROP  P09 P09_c02.jpg scan_box=493,814,801,926 size=700x255
2026-12-01 15:10:02 UTC  CROP  P10 P10_c01.jpg scan_box=652,1014,932,1129 size=700x288
2026-12-01 15:10:02 UTC  CROP  P11 P11_c01.jpg scan_box=143,1148,559,1231 size=700x140
2026-12-01 15:10:02 UTC  CROP  P13 P13_c01.jpg scan_box=235,1302,598,1401 size=700x191
2026-12-01 15:10:02 UTC  CROP  P13 P13_c02.jpg scan_box=612,1287,1252,1393 size=700x116
2026-12-01 15:10:02 UTC  CROP  P14 P14_c01.jpg scan_box=594,1361,1248,1482 size=700x130
2026-12-01 15:10:02 UTC  CROP  P15 P15_c01.jpg scan_box=165,1801,681,1919 size=700x160
2026-12-01 15:10:03 UTC  CROP  P16 P16_c01.jpg scan_box=151,1877,600,1985 size=700x168
2026-12-01 15:10:03 UTC  CROP  P17 P17_c01.jpg scan_box=156,1960,631,2058 size=700x144
2026-12-01 15:10:03 UTC  CROP  P18 P18_c01.jpg scan_box=151,2020,643,2262 size=700x344
2026-12-01 15:10:03 UTC  CROP  P18 P18_c02.jpg scan_box=693,2008,1249,2134 size=700x159
2026-12-01 15:10:03 UTC  CROP  P18 P18_c03.jpg scan_box=978,2115,1632,2283 size=700x180
2026-12-01 15:10:03 UTC  CROP  P20 P20_c01.jpg scan_box=1152,55,1640,376 size=700x460 on=page.jpg
2026-12-01 15:10:03 UTC  CROP  P22 P22_c01.jpg scan_box=1228,1817,1672,1969 size=700x240 on=page.jpg
2026-12-01 15:10:03 UTC  CROP  P23 P23_c01.jpg scan_box=1228,1905,1676,2085 size=700x281 on=page.jpg
2026-12-01 15:10:03 UTC  CROP  P24 P24_c01.jpg scan_box=548,1338,1204,1578 size=700x256 on=page.jpg
2026-12-01 15:10:03 UTC  CROP  P25 P25_c01.jpg scan_box=240,2089,744,2341 size=700x350 on=page.jpg
2026-12-01 15:10:27 UTC  CROP  P08 P08_c02.jpg scan_box=209,810,429,873 size=700x200 on=G02
2026-12-01 15:10:27 UTC  CROP  P09 P09_c03.jpg scan_box=114,788,427,861 size=700x163
2026-12-01 15:10:27 UTC  CROP  P10 P10_c02.jpg scan_box=83,1019,347,1123 size=700x276
2026-12-01 15:10:27 UTC  CROP  P10 P10_c03.jpg scan_box=957,1017,1493,1110 size=700x121
2026-12-01 15:10:27 UTC  CROP  P15 P15_c02.jpg scan_box=151,1749,640,1842 size=700x133
2026-12-01 15:10:27 UTC  CROP  P16 P16_c02.jpg scan_box=637,1873,1155,1934 size=700x82
2026-12-01 15:10:27 UTC  CROP  P17 P17_c02.jpg scan_box=548,1933,1021,2038 size=700x155
2026-12-01 15:10:27 UTC  CROP  P20 P20_c02.jpg scan_box=1248,611,1608,759 size=700x288 on=page.jpg
2026-12-01 15:10:27 UTC  CROP  P22 P22_c02.jpg scan_box=272,1026,1196,1210 size=700x139 on=page.jpg
2026-12-01 15:10:27 UTC  CROP  P23 P23_c02.jpg scan_box=428,1661,1364,1838 size=700x132 on=page.jpg
2026-12-01 15:10:27 UTC  CROP  P24 P24_c02.jpg scan_box=1153,1742,1648,1904 size=700x229 on=G04
2026-12-01 15:10:28 UTC  CROP  P25 P25_c02.jpg scan_box=440,2205,1160,2337 size=700x128 on=page.jpg
2026-12-01 15:10:28 UTC  CROP  P09 P09_c04.jpg scan_box=883,604,1422,692 size=700x114 on=G02
2026-12-01 15:10:28 UTC  CROP  P02 P02_c02.jpg scan_box=1407,50,1644,112 size=700x183
2026-12-01 15:11:10 UTC  READINGS  places=22 letters=40 seen_sha256=54bf364a5d1ff6f067feb491456cb2c70629203996a160fc80404d1fd51d6fe2
2026-12-01 15:11:26 UTC  CROP  P06 P06_c04.jpg scan_box=1222,242,1322,303 size=700x427 on=G01
2026-12-01 15:11:26 UTC  CROP  P06 P06_c05.jpg scan_box=1304,305,1600,361 size=700x132 on=G01
2026-12-01 15:11:26 UTC  CROP  P20 P20_c03.jpg scan_box=503,983,1110,1064 size=700x93 on=G03
2026-12-01 15:11:26 UTC  CROP  P22 P22_c03.jpg scan_box=1155,1775,1652,1900 size=700x176 on=G04
2026-12-01 15:11:26 UTC  CROP  P23 P23_c03.jpg scan_box=285,2125,841,2269 size=700x181 on=G04
2026-12-01 15:11:26 UTC  CROP  P24 P24_c03.jpg scan_box=983,2112,1634,2266 size=700x166 on=G04
2026-12-01 15:11:26 UTC  CROP  P25 P25_c03.jpg scan_box=724,27,1468,180 size=700x144 on=page.jpg
2026-12-01 15:11:26 UTC  CROP  P17 P17_c03.jpg scan_box=297,1843,366,1909 size=700x670 on=G04
2026-12-01 15:11:26 UTC  CROP  P17 P17_c04.jpg scan_box=496,1970,645,2050 size=700x376 on=G04
2026-12-01 15:11:26 UTC  CROP  P16 P16_c03.jpg scan_box=515,1755,1031,1830 size=700x102 on=G04
2026-12-01 15:11:26 UTC  CROP  P15 P15_c03.jpg scan_box=1121,1542,1481,1710 size=700x327 on=G04
2026-12-01 15:11:26 UTC  CROP  P07 P07_c02.jpg scan_box=1437,474,1540,545 size=700x483 on=G01
2026-12-01 15:11:26 UTC  CROP  P13 P13_c03.jpg scan_box=598,1305,698,1383 size=700x546 on=G03
2026-12-01 15:12:32 UTC  APPLY  places=22 changed=6 page_sha256=da873315eb71ee720e74e426eb9256d88fd35c43b53141288cef9d288545a13b answers_sha256=a2e2da8564bf7ff4ae64246f7d40fb13e6cb3d98057c8be22483e2bf6af6fbad unknown_commands=0
2026-12-01 15:12:33 UTC  DONE  all conditions hold
2026-12-01 15:38:51 UTC  DONE  all conditions hold
```
