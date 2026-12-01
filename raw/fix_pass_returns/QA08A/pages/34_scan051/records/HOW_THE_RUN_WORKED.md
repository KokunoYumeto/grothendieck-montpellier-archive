# How the run worked: QA08A_34_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_051

Page: cote 34, scan 51. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 52 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 12:52:24 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=0
2026-12-01 12:52:45 UTC  CROP  P01 P01_c01.jpg scan_box=952,46,1266,119 size=700x163
2026-12-01 12:52:46 UTC  CROP  P01 P01_c02.jpg scan_box=1210,46,1512,115 size=700x160
2026-12-01 12:52:47 UTC  CROP  P02 P02_c01.jpg scan_box=908,135,1312,197 size=700x107
2026-12-01 12:52:47 UTC  CROP  P03 P03_c01.jpg scan_box=351,301,505,365 size=700x291
2026-12-01 12:52:48 UTC  CROP  P04 P04_c01.jpg scan_box=648,300,926,368 size=700x171
2026-12-01 12:52:48 UTC  CROP  P04 P04_c02.jpg scan_box=935,301,1262,366 size=700x139
2026-12-01 12:53:07 UTC  CROP  P05 P05_c01.jpg scan_box=224,399,884,590 size=700x203 on=page.jpg
2026-12-01 12:53:08 UTC  CROP  P05 P05_c02.jpg scan_box=864,388,1604,590 size=700x191 on=page.jpg
2026-12-01 12:53:08 UTC  CROP  P05 P05_c03.jpg scan_box=240,567,907,735 size=700x176 on=page.jpg
2026-12-01 12:53:09 UTC  CROP  P05 P05_c04.jpg scan_box=895,555,1615,735 size=700x175 on=page.jpg
2026-12-01 12:53:09 UTC  CROP  P05 P05_c05.jpg scan_box=243,727,895,883 size=700x167 on=page.jpg
2026-12-01 12:53:10 UTC  CROP  P05 P05_c06.jpg scan_box=887,711,1634,898 size=700x175 on=page.jpg
2026-12-01 12:53:26 UTC  CROP  P06 P06_c01.jpg scan_box=228,852,907,1039 size=700x193 on=page.jpg
2026-12-01 12:53:27 UTC  CROP  P06 P06_c02.jpg scan_box=902,856,1631,1001 size=700x139 on=page.jpg
2026-12-01 12:53:27 UTC  CROP  P06 P06_c03.jpg scan_box=514,993,690,1081 size=700x350 on=page.jpg
2026-12-01 12:53:28 UTC  CROP  P07 P07_c01.jpg scan_box=358,1045,604,1093 size=700x137
2026-12-01 12:53:28 UTC  CROP  P08 P08_c01.jpg scan_box=550,1016,1023,1093 size=700x114
2026-12-01 12:53:29 UTC  CROP  P08 P08_c02.jpg scan_box=1020,992,1636,1091 size=700x113
2026-12-01 12:53:39 UTC  CROP  P08 P08_c03.jpg scan_box=1078,1027,1661,1134 size=700x128 on=page.jpg
2026-12-01 12:53:40 UTC  CROP  P09 P09_c01.jpg scan_box=255,1119,930,1332 size=700x221 on=page.jpg
2026-12-01 12:53:40 UTC  CROP  P09 P09_c02.jpg scan_box=914,1126,1654,1336 size=700x199 on=page.jpg
2026-12-01 12:53:41 UTC  CROP  P09 P09_c03.jpg scan_box=259,1332,933,1492 size=700x166 on=page.jpg
2026-12-01 12:53:41 UTC  CROP  P09 P09_c04.jpg scan_box=914,1324,1638,1458 size=700x130 on=page.jpg
2026-12-01 12:53:42 UTC  CROP  P10 P10_c01.jpg scan_box=909,1583,1416,1656 size=700x101
2026-12-01 12:53:52 UTC  CROP  P09 P09_c05.jpg scan_box=293,1180,571,1302 size=700x307 on=page.jpg
2026-12-01 12:53:52 UTC  CROP  P09 P09_c06.jpg scan_box=742,1260,1295,1332 size=700x91 on=page.jpg
2026-12-01 12:53:53 UTC  CROP  P09 P09_c07.jpg scan_box=967,1339,1215,1424 size=700x240 on=page.jpg
2026-12-01 12:53:53 UTC  CROP  P10 P10_c02.jpg scan_box=276,1686,623,1753 size=700x135
2026-12-01 12:53:54 UTC  CROP  P11 P11_c01.jpg scan_box=275,1760,357,1824 size=700x546
2026-12-01 12:53:54 UTC  CROP  P13 P13_c01.jpg scan_box=672,1810,910,1878 size=700x200
2026-12-01 12:53:55 UTC  CROP  P14 P14_c01.jpg scan_box=415,1898,706,1977 size=700x190
2026-12-01 12:53:55 UTC  CROP  P14 P14_c02.jpg scan_box=708,1882,1011,1960 size=700x180
2026-12-01 12:54:09 UTC  CROP  P10 P10_c03.jpg scan_box=1146,1542,1622,1646 size=700x153
2026-12-01 12:54:10 UTC  CROP  P16 P16_c01.jpg scan_box=783,1931,1212,2037 size=700x173
2026-12-01 12:54:10 UTC  CROP  P17 P17_c01.jpg scan_box=1431,1971,1651,2039 size=700x216
2026-12-01 12:54:11 UTC  CROP  P19 P19_c01.jpg scan_box=283,2046,536,2122 size=700x210
2026-12-01 12:54:11 UTC  CROP  P20 P20_c01.jpg scan_box=519,2039,871,2112 size=700x145
2026-12-01 12:54:12 UTC  CROP  P09 P09_c08.jpg scan_box=1085,1282,1410,1348 size=700x142 on=page.jpg
2026-12-01 12:55:45 UTC  CROP  P02 P02_c02.jpg scan_box=944,126,1295,186 size=700x120
2026-12-01 12:55:46 UTC  CROP  P05 P05_c07.jpg scan_box=1531,289,1654,365 size=700x433 on=page.jpg
2026-12-01 12:55:46 UTC  CROP  P08 P08_c04.jpg scan_box=248,1074,484,1161 size=700x258
2026-12-01 12:55:47 UTC  CROP  P09 P09_c09.jpg scan_box=944,1164,1501,1245 size=700x102 on=page.jpg
2026-12-01 12:55:47 UTC  CROP  P10 P10_c04.jpg scan_box=909,1540,1436,1629 size=700x118
2026-12-01 12:55:48 UTC  CROP  P17 P17_c02.jpg scan_box=1411,1938,1635,2035 size=700x303
2026-12-01 12:55:48 UTC  CROP  P18 P18_c01.jpg scan_box=1504,2017,1639,2063 size=700x239
2026-12-01 12:56:08 UTC  CROP  P06 P06_c04.jpg scan_box=716,936,876,1009 size=700x319 on=page.jpg
2026-12-01 12:56:08 UTC  CROP  P09 P09_c10.jpg scan_box=1017,1271,1379,1325 size=700x104 on=page.jpg
2026-12-01 12:56:09 UTC  CROP  P09 P09_c11.jpg scan_box=243,1320,899,1408 size=700x94 on=page.jpg
2026-12-01 12:56:10 UTC  CROP  P05 P05_c08.jpg scan_box=247,472,869,556 size=700x95 on=page.jpg
2026-12-01 12:56:10 UTC  CROP  P06 P06_c05.jpg scan_box=1253,700,1608,780 size=700x158 on=page.jpg
2026-12-01 12:56:11 UTC  CROP  P08 P08_c05.jpg scan_box=796,1027,1410,1138 size=700x127 on=page.jpg
2026-12-01 12:56:11 UTC  CROP  P13 P13_c02.jpg scan_box=689,1813,769,1876 size=700x551
2026-12-01 12:56:50 UTC  READINGS  places=20 letters=35 seen_sha256=a41009be0f0cd928ffc106cc010f38d818281493c532a76bbbc7c88335d11694
2026-12-01 12:57:38 UTC  CROP  P06 P06_c06.jpg scan_box=632,883,876,982 size=700x284 on=page.jpg
2026-12-01 12:57:38 UTC  CROP  P06 P06_c07.jpg scan_box=1341,365,1513,457 size=700x374 on=page.jpg
2026-12-01 12:57:39 UTC  CROP  P06 P06_c08.jpg scan_box=1043,799,1516,902 size=700x152 on=page.jpg
2026-12-01 12:57:40 UTC  CROP  P09 P09_c12.jpg scan_box=1027,1080,1336,1179 size=700x224 on=G02
2026-12-01 12:57:40 UTC  CROP  P09 P09_c13.jpg scan_box=262,1163,479,1248 size=700x274 on=G02
2026-12-01 12:57:40 UTC  CROP  P08 P08_c06.jpg scan_box=1440,965,1572,1059 size=700x498 on=G02
2026-12-01 12:57:41 UTC  CROP  P19 P19_c02.jpg scan_box=484,2048,658,2095 size=700x189 on=G04
2026-12-01 12:58:05 UTC  CROP  P06 P06_c09.jpg scan_box=1028,818,1311,891 size=700x181 on=page.jpg
2026-12-01 13:00:55 UTC  APPLY  places=20 changed=10 page_sha256=2964ae5cffa673e916ee6056f92c02a0b3978ca1bb0b7682b260e96652bbe195 answers_sha256=0cb7c1e82df15c84b65fd72e61596bfee81373387e4cb338c9d55897107ffcda unknown_commands=0
2026-12-01 13:02:21 UTC  APPLY  places=20 changed=10 page_sha256=2964ae5cffa673e916ee6056f92c02a0b3978ca1bb0b7682b260e96652bbe195 answers_sha256=8b0908318fbbd42f382a91994a2de5fea29863463e5d6e0436a961159d8e10df unknown_commands=0
2026-12-01 13:02:53 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
