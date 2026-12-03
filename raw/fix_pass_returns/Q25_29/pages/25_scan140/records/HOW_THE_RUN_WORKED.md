# How the run worked: Q25_29_25_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_29_25_140

Page: cote 25, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 89 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 109 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

89 places listed.

| by choice | places |
|---|---|
| mine | 80 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 6 |
| PLAIN | 14 |
| SENSE | 4 |
| SKELETON | 10 |
| STROKE | 45 |

| confidence | places |
|---|---|
| high | 50 |
| low | 5 |
| medium | 34 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 89 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:06:47 UTC  PLACES  places=89 pictures=1 his=0 placed_by_map=0
2026-12-03 14:09:38 UTC  CROP  P01 P01_c01.jpg scan_box=259,242,502,345 size=700x297 on=page.jpg
2026-12-03 14:09:38 UTC  CROP  P02 P02_c01.jpg scan_box=493,242,697,353 size=700x381 on=page.jpg
2026-12-03 14:09:38 UTC  CROP  P03 P03_c01.jpg scan_box=161,344,404,434 size=700x259 on=page.jpg
2026-12-03 14:09:38 UTC  CROP  P04 P04_c01.jpg scan_box=221,417,566,507 size=700x183 on=page.jpg
2026-12-03 14:09:38 UTC  CROP  P05 P05_c01.jpg scan_box=548,413,1208,515 size=700x108 on=page.jpg
2026-12-03 14:09:39 UTC  CROP  P06 P06_c01.jpg scan_box=233,506,757,596 size=700x120 on=page.jpg
2026-12-03 14:10:46 UTC  CROP  P05 P05_c02.jpg scan_box=1156,417,1607,507 size=700x140 on=page.jpg
2026-12-03 14:10:46 UTC  CROP  P07 P07_c01.jpg scan_box=221,579,876,660 size=700x87 on=page.jpg
2026-12-03 14:10:47 UTC  CROP  P08 P08_c01.jpg scan_box=221,660,948,741 size=700x78 on=page.jpg
2026-12-03 14:10:47 UTC  CROP  P09 P09_c01.jpg scan_box=221,736,459,826 size=700x265 on=page.jpg
2026-12-03 14:10:47 UTC  CROP  P10 P10_c01.jpg scan_box=442,732,1118,826 size=700x97 on=page.jpg
2026-12-03 14:10:47 UTC  CROP  P11 P11_c01.jpg scan_box=1365,732,1480,830 size=700x597 on=page.jpg
2026-12-03 14:10:47 UTC  CROP  P16 P16_c01.jpg scan_box=671,796,927,886 size=700x246 on=page.jpg
2026-12-03 14:10:47 UTC  CROP  P21 P21_c01.jpg scan_box=1220,864,1612,958 size=700x168 on=page.jpg
2026-12-03 14:12:10 UTC  CROP  P07 P07_c02.jpg scan_box=863,579,1616,660 size=700x75 on=page.jpg
2026-12-03 14:12:10 UTC  CROP  P08 P08_c02.jpg scan_box=871,660,1114,741 size=700x233 on=page.jpg
2026-12-03 14:12:11 UTC  CROP  P10 P10_c02.jpg scan_box=1088,740,1480,813 size=700x130 on=page.jpg
2026-12-03 14:12:11 UTC  CROP  P11 P11_c02.jpg scan_box=1479,732,1590,826 size=700x593 on=page.jpg
2026-12-03 14:12:11 UTC  CROP  P12 P12_c01.jpg scan_box=1569,736,1692,826 size=700x512 on=page.jpg
2026-12-03 14:12:11 UTC  CROP  P13 P13_c01.jpg scan_box=229,817,349,877 size=700x350 on=page.jpg
2026-12-03 14:12:11 UTC  CROP  P14 P14_c01.jpg scan_box=340,804,472,890 size=700x456 on=page.jpg
2026-12-03 14:12:11 UTC  CROP  P15 P15_c01.jpg scan_box=455,809,629,881 size=700x290 on=page.jpg
2026-12-03 14:12:12 UTC  CROP  P16 P16_c02.jpg scan_box=616,804,736,890 size=700x502 on=page.jpg
2026-12-03 14:12:12 UTC  CROP  P17 P17_c01.jpg scan_box=718,800,1144,894 size=700x154 on=page.jpg
2026-12-03 14:12:12 UTC  CROP  P18 P18_c01.jpg scan_box=1126,809,1361,890 size=700x241 on=page.jpg
2026-12-03 14:12:12 UTC  CROP  P19 P19_c01.jpg scan_box=1343,809,1561,890 size=700x260 on=page.jpg
2026-12-03 14:12:12 UTC  CROP  P20 P20_c01.jpg scan_box=1530,804,1684,890 size=700x391 on=page.jpg
2026-12-03 14:12:12 UTC  CROP  P21 P21_c02.jpg scan_box=378,868,629,967 size=700x276 on=page.jpg
2026-12-03 14:12:13 UTC  CROP  P22 P22_c01.jpg scan_box=620,881,740,954 size=700x426 on=page.jpg
2026-12-03 14:12:13 UTC  CROP  P23 P23_c01.jpg scan_box=727,881,1038,962 size=700x182 on=page.jpg
2026-12-03 14:12:13 UTC  CROP  P24 P24_c01.jpg scan_box=1037,877,1612,958 size=700x99 on=page.jpg
2026-12-03 14:13:59 UTC  CROP  P18 P18_c02.jpg scan_box=1331,809,1544,881 size=700x237 on=page.jpg
2026-12-03 14:13:59 UTC  CROP  P20 P20_c02.jpg scan_box=229,881,391,958 size=700x333 on=page.jpg
2026-12-03 14:13:59 UTC  CROP  P25 P25_c01.jpg scan_box=229,953,770,1039 size=700x111 on=page.jpg
2026-12-03 14:14:00 UTC  CROP  P26 P26_c01.jpg scan_box=761,941,1229,1043 size=700x153 on=page.jpg
2026-12-03 14:14:00 UTC  CROP  P27 P27_c01.jpg scan_box=1211,958,1561,1039 size=700x162 on=page.jpg
2026-12-03 14:14:00 UTC  CROP  P28 P28_c01.jpg scan_box=233,1026,902,1111 size=700x89 on=page.jpg
2026-12-03 14:14:00 UTC  CROP  P29 P29_c01.jpg scan_box=1199,1026,1318,1120 size=700x553 on=page.jpg
2026-12-03 14:14:00 UTC  CROP  P30 P30_c01.jpg scan_box=1288,1030,1382,1111 size=700x603 on=page.jpg
2026-12-03 14:14:01 UTC  CROP  P31 P31_c01.jpg scan_box=1356,1013,1539,1120 size=700x409 on=page.jpg
2026-12-03 14:14:01 UTC  CROP  P32 P32_c01.jpg scan_box=1530,1030,1612,1111 size=700x691 on=page.jpg
2026-12-03 14:14:01 UTC  CROP  P33 P33_c01.jpg scan_box=1594,1026,1692,1120 size=700x671 on=page.jpg
2026-12-03 14:14:01 UTC  CROP  P34 P34_c01.jpg scan_box=233,1094,906,1188 size=700x98 on=page.jpg
2026-12-03 14:14:01 UTC  CROP  P35 P35_c01.jpg scan_box=221,1166,689,1265 size=700x148 on=page.jpg
2026-12-03 14:14:01 UTC  CROP  P36 P36_c01.jpg scan_box=680,1171,1267,1269 size=700x117 on=page.jpg
2026-12-03 14:14:02 UTC  CROP  P37 P37_c01.jpg scan_box=225,1251,451,1346 size=700x294 on=page.jpg
2026-12-03 14:14:02 UTC  CROP  P38 P38_c01.jpg scan_box=437,1256,578,1337 size=700x402 on=page.jpg
2026-12-03 14:14:02 UTC  CROP  P39 P39_c01.jpg scan_box=561,1247,765,1350 size=700x353 on=page.jpg
2026-12-03 14:14:02 UTC  CROP  P40 P40_c01.jpg scan_box=739,1251,1382,1346 size=700x103 on=page.jpg
2026-12-03 14:14:02 UTC  CROP  P41 P41_c01.jpg scan_box=221,1320,459,1427 size=700x315 on=page.jpg
2026-12-03 14:14:59 UTC  CROP  P34 P34_c02.jpg scan_box=880,1094,1684,1188 size=700x82 on=page.jpg
2026-12-03 14:14:59 UTC  CROP  P40 P40_c02.jpg scan_box=1331,1243,1624,1341 size=700x234 on=page.jpg
2026-12-03 14:14:59 UTC  CROP  P42 P42_c01.jpg scan_box=382,1320,1029,1418 size=700x106 on=page.jpg
2026-12-03 14:14:59 UTC  CROP  P43 P43_c01.jpg scan_box=221,1388,353,1486 size=700x520 on=page.jpg
2026-12-03 14:14:59 UTC  CROP  P44 P44_c01.jpg scan_box=327,1388,982,1486 size=700x105 on=page.jpg
2026-12-03 14:14:59 UTC  CROP  P45 P45_c01.jpg scan_box=939,1388,1135,1482 size=700x336 on=page.jpg
2026-12-03 14:14:59 UTC  CROP  P47 P47_c01.jpg scan_box=1126,1383,1382,1490 size=700x293 on=page.jpg
2026-12-03 14:15:00 UTC  CROP  P49 P49_c01.jpg scan_box=246,1469,867,1559 size=700x101 on=page.jpg
2026-12-03 14:15:00 UTC  CROP  P50 P50_c01.jpg scan_box=884,1464,1391,1563 size=700x137 on=page.jpg
2026-12-03 14:15:00 UTC  CROP  P51 P51_c01.jpg scan_box=225,1524,472,1635 size=700x315 on=page.jpg
2026-12-03 14:15:00 UTC  CROP  P53 P53_c01.jpg scan_box=778,1528,1033,1635 size=700x294 on=page.jpg
2026-12-03 14:15:00 UTC  CROP  P54 P54_c01.jpg scan_box=1037,1537,1352,1631 size=700x209 on=page.jpg
2026-12-03 14:15:00 UTC  CROP  P56 P56_c01.jpg scan_box=722,1601,1288,1708 size=700x132 on=page.jpg
2026-12-03 14:15:01 UTC  CROP  P57 P57_c01.jpg scan_box=1241,1605,1603,1695 size=700x174 on=page.jpg
2026-12-03 14:15:01 UTC  CROP  P58 P58_c01.jpg scan_box=233,1677,468,1784 size=700x319 on=page.jpg
2026-12-03 14:15:01 UTC  CROP  P59 P59_c01.jpg scan_box=425,1677,663,1784 size=700x315 on=page.jpg
2026-12-03 14:15:01 UTC  CROP  P60 P60_c01.jpg scan_box=646,1669,872,1780 size=700x344 on=page.jpg
2026-12-03 14:15:01 UTC  CROP  P61 P61_c01.jpg scan_box=829,1673,1242,1776 size=700x175 on=page.jpg
2026-12-03 14:15:01 UTC  CROP  P62 P62_c01.jpg scan_box=242,1750,451,1852 size=700x342 on=page.jpg
2026-12-03 14:15:01 UTC  CROP  P64 P64_c01.jpg scan_box=722,1741,974,1865 size=700x344 on=page.jpg
2026-12-03 14:15:02 UTC  CROP  P65 P65_c01.jpg scan_box=956,1745,1246,1865 size=700x290 on=page.jpg
2026-12-03 14:15:55 UTC  CROP  P42 P42_c02.jpg scan_box=1012,1324,1586,1414 size=700x110 on=page.jpg
2026-12-03 14:15:56 UTC  CROP  P43 P43_c02.jpg scan_box=1509,1324,1667,1418 size=700x416 on=page.jpg
2026-12-03 14:15:56 UTC  CROP  P50 P50_c02.jpg scan_box=233,1533,570,1631 size=700x204 on=page.jpg
2026-12-03 14:15:56 UTC  CROP  P51 P51_c02.jpg scan_box=518,1533,693,1627 size=700x376 on=page.jpg
2026-12-03 14:15:56 UTC  CROP  P53 P53_c02.jpg scan_box=1131,1528,1318,1635 size=700x401 on=page.jpg
2026-12-03 14:15:56 UTC  CROP  P54 P54_c02.jpg scan_box=1292,1533,1561,1631 size=700x255 on=page.jpg
2026-12-03 14:15:56 UTC  CROP  P57 P57_c02.jpg scan_box=229,1682,493,1776 size=700x249 on=page.jpg
2026-12-03 14:15:56 UTC  CROP  P58 P58_c02.jpg scan_box=484,1673,608,1776 size=700x581 on=page.jpg
2026-12-03 14:15:57 UTC  CROP  P60 P60_c02.jpg scan_box=799,1677,1033,1776 size=700x296 on=page.jpg
2026-12-03 14:15:57 UTC  CROP  P61 P61_c02.jpg scan_box=1058,1677,1671,1784 size=700x122 on=page.jpg
2026-12-03 14:15:57 UTC  CROP  P66 P66_c01.jpg scan_box=225,1835,468,1925 size=700x259 on=page.jpg
2026-12-03 14:15:57 UTC  CROP  P67 P67_c01.jpg scan_box=437,1835,1097,1925 size=700x95 on=page.jpg
2026-12-03 14:15:57 UTC  CROP  P67 P67_c02.jpg scan_box=1080,1835,1654,1925 size=700x110 on=page.jpg
2026-12-03 14:15:57 UTC  CROP  P69 P69_c01.jpg scan_box=416,1903,527,2006 size=700x650 on=page.jpg
2026-12-03 14:15:57 UTC  CROP  P71 P71_c01.jpg scan_box=540,1907,757,2001 size=700x303 on=page.jpg
2026-12-03 14:15:58 UTC  CROP  P72 P72_c01.jpg scan_box=693,1899,1310,2006 size=700x121 on=page.jpg
2026-12-03 14:15:58 UTC  CROP  P73 P73_c01.jpg scan_box=1190,1907,1684,2010 size=700x146 on=page.jpg
2026-12-03 14:15:58 UTC  CROP  P75 P75_c01.jpg scan_box=608,1984,1361,2074 size=700x84 on=page.jpg
2026-12-03 14:15:58 UTC  CROP  P76 P76_c01.jpg scan_box=582,2056,1267,2142 size=700x88 on=page.jpg
2026-12-03 14:17:23 UTC  CROP  P26 P26_c02.jpg scan_box=952,936,1148,1035 size=700x354 on=page.jpg
2026-12-03 14:17:23 UTC  CROP  P48 P48_c01.jpg scan_box=1305,1392,1663,1482 size=700x176 on=page.jpg
2026-12-03 14:17:23 UTC  CROP  P55 P55_c01.jpg scan_box=225,1605,906,1703 size=700x101 on=page.jpg
2026-12-03 14:17:23 UTC  CROP  P59 P59_c02.jpg scan_box=608,1686,863,1771 size=700x233 on=page.jpg
2026-12-03 14:17:23 UTC  CROP  P73 P73_c02.jpg scan_box=229,1984,702,2074 size=700x133 on=page.jpg
2026-12-03 14:17:23 UTC  CROP  P75 P75_c02.jpg scan_box=1305,1980,1680,2074 size=700x175 on=page.jpg
2026-12-03 14:17:24 UTC  CROP  P76 P76_c02.jpg scan_box=229,2052,770,2142 size=700x116 on=page.jpg
2026-12-03 14:17:24 UTC  CROP  P82 P82_c01.jpg scan_box=229,2124,923,2219 size=700x96 on=page.jpg
2026-12-03 14:17:24 UTC  CROP  P85 P85_c01.jpg scan_box=905,2120,1552,2214 size=700x102 on=page.jpg
2026-12-03 14:17:24 UTC  CROP  P88 P88_c01.jpg scan_box=229,2193,893,2304 size=700x117 on=page.jpg
2026-12-03 14:18:07 UTC  CROP  P77 P77_c01.jpg scan_box=812,2056,982,2155 size=700x408 on=page.jpg
2026-12-03 14:18:08 UTC  CROP  P78 P78_c01.jpg scan_box=948,2056,1288,2150 size=700x194 on=page.jpg
2026-12-03 14:18:08 UTC  CROP  P79 P79_c01.jpg scan_box=1220,2048,1382,2150 size=700x441 on=page.jpg
2026-12-03 14:18:08 UTC  CROP  P81 P81_c01.jpg scan_box=1360,2044,1675,2155 size=700x247 on=page.jpg
2026-12-03 14:18:08 UTC  CROP  P83 P83_c01.jpg scan_box=229,2116,855,2231 size=700x129 on=page.jpg
2026-12-03 14:18:08 UTC  CROP  P84 P84_c01.jpg scan_box=744,2116,927,2219 size=700x394 on=page.jpg
2026-12-03 14:18:08 UTC  CROP  P86 P86_c01.jpg scan_box=1343,2120,1454,2227 size=700x675 on=page.jpg
2026-12-03 14:18:09 UTC  CROP  P87 P87_c01.jpg scan_box=1407,2124,1675,2223 size=700x259 on=page.jpg
2026-12-03 14:18:09 UTC  CROP  P89 P89_c01.jpg scan_box=850,2180,1199,2312 size=700x265 on=page.jpg
2026-12-03 14:22:34 UTC  READINGS  places=89 letters=89 seen_sha256=edc8ac05e864815d55e6f525d046c3d31374d0e1c20b91de09a0a23421722ee1
2026-12-03 14:29:18 UTC  APPLY  places=89 changed=89 page_sha256=5aea16bb713179981ece983a71d2431211da95ca8f0f8fc35b575b7fd0a5920d answers_sha256=1e8524e4c3ca1d7f9c78ecb8d584b320578e8fdd6d9b7a0c9e3531aa620dc4d5 unknown_commands=0
2026-12-03 14:29:18 UTC  DONE  all conditions hold
2026-12-03 14:43:34 UTC  APPLY  places=89 changed=89 page_sha256=22a602b08aafe47a26968a2b1cf621aa870c1eadc4f13e974376c6aabe5f7d0b answers_sha256=1f2c97a14a067f2d245e36bd5d2d04de2e810eeb75959d09aa3ca61a39c8018b unknown_commands=0
2026-12-03 14:43:34 UTC  DONE  all conditions hold
2026-12-03 14:45:30 UTC  DONE  all conditions hold
```
