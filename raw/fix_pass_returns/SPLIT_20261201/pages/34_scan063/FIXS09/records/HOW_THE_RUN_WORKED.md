# How the run worked: FIXS09_34_063

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_063

Page: cote 34, scan 63. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:10 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=21
2026-12-01 15:10:18 UTC  CROP  P01 P01_c01.jpg scan_box=410,66,508,111 size=700x321
2026-12-01 15:10:20 UTC  CROP  P04 P04_c01.jpg scan_box=675,267,794,335 size=700x400
2026-12-01 15:10:22 UTC  CROP  P05 P05_c01.jpg scan_box=929,237,1370,350 size=700x179
2026-12-01 15:10:25 UTC  CROP  P06 P06_c01.jpg scan_box=1077,341,1362,450 size=700x268
2026-12-01 15:10:26 UTC  CROP  P07 P07_c01.jpg scan_box=1133,456,1370,515 size=700x174
2026-12-01 15:10:27 UTC  CROP  P08 P08_c01.jpg scan_box=1180,491,1456,576 size=700x216
2026-12-01 15:10:28 UTC  CROP  P09 P09_c01.jpg scan_box=574,583,718,661 size=700x379
2026-12-01 15:10:29 UTC  CROP  P10 P10_c01.jpg scan_box=1169,772,1447,840 size=700x171
2026-12-01 15:10:31 UTC  CROP  P11 P11_c01.jpg scan_box=260,1064,476,1144 size=700x259
2026-12-01 15:10:34 UTC  CROP  P12 P12_c01.jpg scan_box=1207,1046,1380,1122 size=700x308
2026-12-01 15:10:36 UTC  CROP  P14 P14_c01.jpg scan_box=416,1125,772,1261 size=700x267
2026-12-01 15:10:38 UTC  CROP  P14 P14_c02.jpg scan_box=770,1118,1275,1211 size=700x129
2026-12-01 15:10:39 UTC  CROP  P14 P14_c03.jpg scan_box=528,1178,672,1255 size=700x374
2026-12-01 15:10:40 UTC  CROP  P16 P16_c01.jpg scan_box=1220,1151,1635,1218 size=700x113
2026-12-01 15:10:42 UTC  CROP  P17 P17_c01.jpg scan_box=1411,1180,1616,1262 size=700x280
2026-12-01 15:10:44 UTC  CROP  P18 P18_c01.jpg scan_box=1405,1734,1654,1849 size=700x323
2026-12-01 15:10:48 UTC  CROP  P26 P26_c01.jpg scan_box=268,1821,442,1894 size=700x294 on=G06
2026-12-01 15:10:51 UTC  CROP  P27 P27_c01.jpg scan_box=1073,1804,1465,1899 size=700x170 on=G06
2026-12-01 15:10:52 UTC  CROP  P29 P29_c01.jpg scan_box=1454,1844,1622,1916 size=700x300 on=G06
2026-12-01 15:10:53 UTC  CROP  P30 P30_c01.jpg scan_box=539,1940,678,2001 size=700x307 on=G06
2026-12-01 15:10:55 UTC  CROP  P32 P32_c01.jpg scan_box=371,2046,618,2123 size=700x218
2026-12-01 15:10:55 UTC  CROP  P33 P33_c01.jpg scan_box=946,2029,1169,2084 size=700x173
2026-12-01 15:11:00 UTC  CROP  P18 P18_c02.jpg scan_box=1435,1422,1654,1513 size=700x291
2026-12-01 15:11:01 UTC  CROP  P24 P24_c01.jpg scan_box=295,1778,474,1846 size=700x266 on=G06
2026-12-01 15:11:02 UTC  CROP  P16 P16_c02.jpg scan_box=1395,1150,1637,1223 size=700x211
2026-12-01 15:11:03 UTC  CROP  P09 P09_c02.jpg scan_box=583,616,710,682 size=700x364
2026-12-01 15:11:04 UTC  CROP  P08 P08_c02.jpg scan_box=1252,481,1445,546 size=700x236
2026-12-01 15:11:05 UTC  CROP  P04 P04_c02.jpg scan_box=539,254,620,332 size=700x674
2026-12-01 15:11:06 UTC  CROP  P30 P30_c02.jpg scan_box=527,1944,672,2002 size=700x280 on=G06
2026-12-01 15:11:06 UTC  CROP  P32 P32_c02.jpg scan_box=254,2042,483,2132 size=700x275
2026-12-01 15:11:07 UTC  CROP  P33 P33_c02.jpg scan_box=951,2030,1243,2081 size=700x122
2026-12-01 15:11:47 UTC  CROP  P05 P05_c02.jpg scan_box=910,226,1366,342 size=700x178
2026-12-01 15:11:48 UTC  CROP  P18 P18_c03.jpg scan_box=1118,1263,1348,1347 size=700x256 on=G04
2026-12-01 15:11:49 UTC  CROP  P26 P26_c02.jpg scan_box=286,1850,823,1913 size=700x82 on=G06
2026-12-01 15:11:50 UTC  CROP  P29 P29_c02.jpg scan_box=1461,1874,1621,2015 size=700x617 on=G06
2026-12-01 15:11:51 UTC  CROP  P14 P14_c04.jpg scan_box=422,1135,580,1194 size=700x261
2026-12-01 15:11:52 UTC  CROP  P24 P24_c02.jpg scan_box=1422,1646,1632,1738 size=700x307
2026-12-01 15:11:52 UTC  CROP  P32 P32_c03.jpg scan_box=485,2051,753,2100 size=700x128
2026-12-01 15:11:54 UTC  CROP  P16 P16_c03.jpg scan_box=250,1246,371,1341 size=700x550
2026-12-01 15:12:35 UTC  READINGS  places=21 letters=35 seen_sha256=f2ec08bf65913b2e1a5172b0649c3069b30f505e8aa3270f11da91ba98979ad7
2026-12-01 15:13:15 UTC  CROP  P10 P10_c02.jpg scan_box=1139,764,1460,849 size=700x185
2026-12-01 15:13:16 UTC  CROP  P29 P29_c03.jpg scan_box=1247,1838,1654,1932 size=700x162 on=G06
2026-12-01 15:13:16 UTC  CROP  P33 P33_c03.jpg scan_box=851,2026,1160,2092 size=700x150
2026-12-01 15:13:17 UTC  CROP  P27 P27_c02.jpg scan_box=1084,1804,1465,1885 size=700x149 on=G06
2026-12-01 15:13:18 UTC  CROP  P24 P24_c03.jpg scan_box=1414,1659,1636,1725 size=700x208
2026-12-01 15:13:19 UTC  CROP  P08 P08_c03.jpg scan_box=1200,508,1450,554 size=700x129
2026-12-01 15:14:45 UTC  CROP  P10 P10_c03.jpg scan_box=1006,765,1274,847 size=700x214
2026-12-01 15:14:45 UTC  CROP  P18 P18_c04.jpg scan_box=301,1370,557,1465 size=700x260
2026-12-01 15:14:45 UTC  CROP  P04 P04_c03.jpg scan_box=1214,1544,1448,1635 size=700x272 on=G05
2026-12-01 15:14:45 UTC  CROP  P24 P24_c04.jpg scan_box=1430,1617,1641,1741 size=700x411
2026-12-01 15:14:46 UTC  CROP  P29 P29_c04.jpg scan_box=1415,1837,1614,1915 size=700x274 on=G06
2026-12-01 15:16:39 UTC  APPLY  places=21 changed=5 page_sha256=167f157d26f5bb3371c3584344563b805e6b3993b15c288cad52fa17284919bd answers_sha256=5be7bf51ff8565bca84598534b257a88937e7cb1075d90f5719db74f2f1a34e9 unknown_commands=0
2026-12-01 15:16:40 UTC  DONE  all conditions hold
2026-12-01 15:18:08 UTC  DONE  all conditions hold
```
