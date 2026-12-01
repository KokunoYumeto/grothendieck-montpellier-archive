# How the run worked: FIXS07_34_030

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS07_34_030

Page: cote 34, scan 30. Written by tools/done.py from out/progress.log, 2026-12-01 10:30:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 51 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| PLAIN | 5 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 30 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:24:11 UTC  PLACES  places=38 pictures=4 his=0 placed_by_map=0
2026-12-01 10:24:52 UTC  CROP  P03 P03_c01.jpg scan_box=579,71,947,150 size=700x150
2026-12-01 10:24:52 UTC  CROP  P05 P05_c01.jpg scan_box=1307,119,1599,228 size=700x261
2026-12-01 10:24:52 UTC  CROP  P06 P06_c01.jpg scan_box=287,216,914,319 size=700x115
2026-12-01 10:24:53 UTC  CROP  P07 P07_c01.jpg scan_box=295,290,829,397 size=700x140
2026-12-01 10:24:53 UTC  CROP  P07 P07_c02.jpg scan_box=762,287,1284,397 size=700x148
2026-12-01 10:24:53 UTC  CROP  P07 P07_c03.jpg scan_box=1319,289,1603,381 size=700x227
2026-12-01 10:24:54 UTC  CROP  P08 P08_c01.jpg scan_box=1048,612,1551,754 size=700x198 on=page.jpg
2026-12-01 10:24:54 UTC  CROP  P09 P09_c01.jpg scan_box=148,666,465,781 size=700x254 on=page.jpg
2026-12-01 10:24:54 UTC  CROP  P10 P10_c01.jpg scan_box=438,670,858,792 size=700x203 on=page.jpg
2026-12-01 10:24:54 UTC  CROP  P11 P11_c01.jpg scan_box=930,643,1395,803 size=700x241 on=page.jpg
2026-12-01 10:24:55 UTC  CROP  P12 P12_c01.jpg scan_box=1174,692,1548,796 size=700x195 on=page.jpg
2026-12-01 10:24:55 UTC  CROP  P13 P13_c01.jpg scan_box=1292,692,1548,796 size=700x284 on=page.jpg
2026-12-01 10:24:55 UTC  CROP  P14 P14_c01.jpg scan_box=214,740,905,831 size=700x92
2026-12-01 10:24:56 UTC  CROP  P16 P16_c01.jpg scan_box=1076,730,1582,797 size=700x93
2026-12-01 10:24:56 UTC  CROP  P18 P18_c01.jpg scan_box=846,851,1622,914 size=700x57
2026-12-01 10:25:14 UTC  CROP  P08 P08_c02.jpg scan_box=1383,582,1606,674 size=700x289 on=G01
2026-12-01 10:25:14 UTC  CROP  P12 P12_c02.jpg scan_box=1078,605,1548,716 size=700x165 on=page.jpg
2026-12-01 10:25:15 UTC  CROP  P13 P13_c02.jpg scan_box=1296,632,1563,720 size=700x231 on=page.jpg
2026-12-01 10:25:15 UTC  CROP  P07 P07_c04.jpg scan_box=295,401,1063,491 size=700x82 on=G01
2026-12-01 10:25:15 UTC  CROP  P07 P07_c05.jpg scan_box=1031,413,1582,582 size=700x215 on=G01
2026-12-01 10:25:15 UTC  CROP  P19 P19_c01.jpg scan_box=337,1032,1116,1108 size=700x68 on=G02
2026-12-01 10:25:16 UTC  CROP  P20 P20_c01.jpg scan_box=1487,1029,1583,1104 size=700x547 on=G02
2026-12-01 10:25:16 UTC  CROP  P21 P21_c01.jpg scan_box=238,1108,361,1178 size=700x398 on=G02
2026-12-01 10:25:16 UTC  CROP  P22 P22_c01.jpg scan_box=1343,1110,1613,1174 size=700x166 on=G02
2026-12-01 10:25:17 UTC  CROP  P23 P23_c01.jpg scan_box=806,1201,1190,1263 size=700x113
2026-12-01 10:25:17 UTC  CROP  P24 P24_c01.jpg scan_box=698,1259,929,1352 size=700x282
2026-12-01 10:25:17 UTC  CROP  P25 P25_c01.jpg scan_box=1285,1281,1587,1350 size=700x160
2026-12-01 10:25:17 UTC  CROP  P26 P26_c01.jpg scan_box=534,1330,950,1436 size=700x178
2026-12-01 10:25:18 UTC  CROP  P27 P27_c01.jpg scan_box=1397,1338,1649,1451 size=700x314
2026-12-01 10:25:18 UTC  CROP  P28 P28_c01.jpg scan_box=938,1462,1346,1523 size=700x105
2026-12-01 10:25:37 UTC  CROP  P04 P04_c01.jpg scan_box=585,164,673,222 size=700x461
2026-12-01 10:25:37 UTC  CROP  P07 P07_c06.jpg scan_box=800,245,927,316 size=700x391
2026-12-01 10:25:37 UTC  CROP  P10 P10_c02.jpg scan_box=434,681,1102,777 size=700x101 on=page.jpg
2026-12-01 10:25:38 UTC  CROP  P12 P12_c03.jpg scan_box=522,685,1014,819 size=700x191 on=page.jpg
2026-12-01 10:25:38 UTC  CROP  P15 P15_c01.jpg scan_box=938,736,1325,809 size=700x132
2026-12-01 10:25:38 UTC  CROP  P17 P17_c01.jpg scan_box=218,851,736,936 size=700x115
2026-12-01 10:25:38 UTC  CROP  P29 P29_c01.jpg scan_box=356,1540,558,1646 size=700x367
2026-12-01 10:25:39 UTC  CROP  P30 P30_c01.jpg scan_box=664,1512,1164,1689 size=700x248
2026-12-01 10:25:39 UTC  CROP  P31 P31_c01.jpg scan_box=768,1620,1296,1704 size=700x111
2026-12-01 10:25:39 UTC  CROP  P32 P32_c01.jpg scan_box=968,1625,1281,1697 size=700x161
2026-12-01 10:25:39 UTC  CROP  P33 P33_c01.jpg scan_box=706,1722,790,1802 size=700x667
2026-12-01 10:25:40 UTC  CROP  P34 P34_c01.jpg scan_box=845,1724,1367,1809 size=700x114
2026-12-01 10:25:40 UTC  CROP  P35 P35_c01.jpg scan_box=280,1838,545,1889 size=700x135
2026-12-01 10:25:40 UTC  CROP  P36 P36_c01.jpg scan_box=857,1810,1291,1875 size=700x105
2026-12-01 10:25:41 UTC  CROP  P37 P37_c01.jpg scan_box=1324,1764,1670,1874 size=700x223
2026-12-01 10:25:41 UTC  CROP  P38 P38_c01.jpg scan_box=0,841,198,1443 size=230x700 on=page.jpg
2026-12-01 10:26:11 UTC  CROP  P12 P12_c04.jpg scan_box=1174,651,1327,704 size=700x242 on=page.jpg
2026-12-01 10:26:11 UTC  CROP  P13 P13_c03.jpg scan_box=1273,651,1471,712 size=700x216 on=page.jpg
2026-12-01 10:26:12 UTC  CROP  P38 P38_c02.jpg scan_box=0,795,221,1093 size=519x700 on=page.jpg
2026-12-01 10:26:12 UTC  CROP  P37 P37_c02.jpg scan_box=1324,1767,1498,1821 size=700x217
2026-12-01 10:26:12 UTC  CROP  P31 P31_c02.jpg scan_box=784,1616,1081,1664 size=700x113
2026-12-01 10:26:56 UTC  READINGS  places=38 letters=73 seen_sha256=733783d2d104b4cbe6c8a236745746dc5b6c8dbbbc4db1f2606c8fd2069093ab
2026-12-01 10:27:31 UTC  CROP  P06 P06_c02.jpg scan_box=1382,237,1597,307 size=700x228
2026-12-01 10:27:31 UTC  CROP  P06 P06_c03.jpg scan_box=191,312,296,401 size=700x593
2026-12-01 10:27:31 UTC  CROP  P07 P07_c07.jpg scan_box=195,415,410,501 size=700x280
2026-12-01 10:27:31 UTC  CROP  P07 P07_c08.jpg scan_box=199,553,783,673 size=700x144
2026-12-01 10:27:32 UTC  CROP  P07 P07_c09.jpg scan_box=746,549,1148,694 size=700x252
2026-12-01 10:27:32 UTC  CROP  P07 P07_c10.jpg scan_box=1218,489,1589,615 size=700x238
2026-12-01 10:27:32 UTC  CROP  P08 P08_c03.jpg scan_box=1196,586,1406,683 size=700x323 on=G01
2026-12-01 10:27:33 UTC  CROP  P09 P09_c02.jpg scan_box=209,673,400,723 size=700x183 on=page.jpg
2026-12-01 10:27:33 UTC  CROP  P28 P28_c02.jpg scan_box=948,1448,1369,1526 size=700x130
2026-12-01 10:27:33 UTC  CROP  P34 P34_c02.jpg scan_box=1264,1731,1452,1818 size=700x324
2026-12-01 10:27:34 UTC  CROP  P38 P38_c03.jpg scan_box=0,769,240,1070 size=558x700 on=page.jpg
2026-12-01 10:30:20 UTC  APPLY  places=38 changed=18 page_sha256=c8ab60bf6d381a04d6a94e54f0bc184a9e84ceb84625acd1dbe4e6111d80875d answers_sha256=582e8242d684d5ed357f01f2ce8b59be11d656379e8fbfb037cd83ab3ad3a65b unknown_commands=0
2026-12-01 10:30:20 UTC  DONE  all conditions hold
```
