# How the run worked: FIXA19_161-2_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA19_161-2_021

Page: cote 161-2, scan 21. Written by tools/done.py from out/progress.log, 2026-12-01 11:58:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 57 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

57 places listed.

| by choice | places |
|---|---|
| a letter | 38 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 8 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 25 |

| confidence | places |
|---|---|
| high | 41 |
| low | 5 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:09:48 UTC  PLACES  places=57 pictures=6 his=0 placed_by_map=0
2026-12-01 11:10:10 UTC  CROP  P01 P01_c01.jpg scan_box=178,172,692,252 size=700x109
2026-12-01 11:10:10 UTC  CROP  P03 P03_c01.jpg scan_box=1109,255,1202,300 size=700x339
2026-12-01 11:10:10 UTC  CROP  P05 P05_c01.jpg scan_box=1348,335,1451,394 size=700x401
2026-12-01 11:10:10 UTC  CROP  P06 P06_c01.jpg scan_box=492,389,700,460 size=700x239
2026-12-01 11:10:10 UTC  CROP  P08 P08_c01.jpg scan_box=521,475,655,566 size=700x475
2026-12-01 11:10:10 UTC  CROP  P10 P10_c01.jpg scan_box=977,487,1136,545 size=700x255
2026-12-01 11:10:10 UTC  CROP  P12 P12_c01.jpg scan_box=712,550,781,613 size=700x639
2026-12-01 11:10:10 UTC  CROP  P13 P13_c01.jpg scan_box=779,564,907,645 size=700x443
2026-12-01 11:10:19 UTC  CROP  P16 P16_c01.jpg scan_box=1415,637,1584,687 size=700x207
2026-12-01 11:10:19 UTC  CROP  P17 P17_c01.jpg scan_box=758,710,867,779 size=700x443
2026-12-01 11:10:19 UTC  CROP  P19 P19_c01.jpg scan_box=918,782,1125,854 size=700x243
2026-12-01 11:10:19 UTC  CROP  P23 P23_c01.jpg scan_box=893,991,999,1081 size=700x594
2026-12-01 11:10:19 UTC  CROP  P24 P24_c01.jpg scan_box=1347,994,1442,1070 size=700x560
2026-12-01 11:10:19 UTC  CROP  P25 P25_c01.jpg scan_box=302,1069,533,1119 size=700x152
2026-12-01 11:10:19 UTC  CROP  P26 P26_c01.jpg scan_box=1240,1068,1301,1152 size=508x700
2026-12-01 11:10:19 UTC  CROP  P29 P29_c01.jpg scan_box=950,1164,1043,1230 size=700x497
2026-12-01 11:10:29 UTC  CROP  P25 P25_c02.jpg scan_box=307,1101,757,1156 size=700x86 on=G03
2026-12-01 11:10:29 UTC  CROP  P31 P31_c01.jpg scan_box=1123,1234,1210,1308 size=700x595
2026-12-01 11:10:29 UTC  CROP  P32 P32_c01.jpg scan_box=979,1321,1046,1380 size=700x616
2026-12-01 11:10:29 UTC  CROP  P33 P33_c01.jpg scan_box=1173,1317,1311,1380 size=700x320
2026-12-01 11:10:30 UTC  CROP  P36 P36_c01.jpg scan_box=1013,1441,1092,1528 size=636x700
2026-12-01 11:10:30 UTC  CROP  P37 P37_c01.jpg scan_box=1146,1468,1220,1531 size=700x596
2026-12-01 11:10:30 UTC  CROP  P38 P38_c01.jpg scan_box=1557,1480,1643,1550 size=700x570
2026-12-01 11:10:30 UTC  CROP  P42 P42_c01.jpg scan_box=321,1608,532,1695 size=700x289
2026-12-01 11:10:39 UTC  CROP  P44 P44_c01.jpg scan_box=748,1713,1013,1774 size=700x161
2026-12-01 11:10:39 UTC  CROP  P46 P46_c01.jpg scan_box=431,1790,569,1857 size=700x340
2026-12-01 11:10:39 UTC  CROP  P47 P47_c01.jpg scan_box=1465,1780,1547,1849 size=700x589
2026-12-01 11:10:39 UTC  CROP  P48 P48_c01.jpg scan_box=848,1846,1025,1940 size=700x372
2026-12-01 11:10:39 UTC  CROP  P48 P48_c02.jpg scan_box=997,1854,1188,1967 size=700x414
2026-12-01 11:10:39 UTC  CROP  P48 P48_c03.jpg scan_box=1247,1859,1566,1937 size=700x171
2026-12-01 11:10:40 UTC  CROP  P49 P49_c01.jpg scan_box=458,1947,594,2011 size=700x329
2026-12-01 11:10:40 UTC  CROP  P49 P49_c02.jpg scan_box=615,1946,907,2015 size=700x165
2026-12-01 11:10:48 UTC  CROP  P50 P50_c01.jpg scan_box=1012,1945,1171,2006 size=700x269
2026-12-01 11:10:49 UTC  CROP  P51 P51_c01.jpg scan_box=1446,1952,1521,1999 size=700x439
2026-12-01 11:10:49 UTC  CROP  P52 P52_c01.jpg scan_box=1549,1938,1605,1996 size=676x700
2026-12-01 11:10:49 UTC  CROP  P54 P54_c01.jpg scan_box=1288,2007,1506,2098 size=700x292
2026-12-01 11:10:49 UTC  CROP  P55 P55_c01.jpg scan_box=1509,2010,1637,2098 size=700x481
2026-12-01 11:10:49 UTC  CROP  P55 P55_c02.jpg scan_box=1417,1871,1724,2013 size=700x324 on=page.jpg
2026-12-01 11:10:49 UTC  CROP  P56 P56_c01.jpg scan_box=312,2096,469,2157 size=700x272 on=G06
2026-12-01 11:10:49 UTC  CROP  P02 P02_c01.jpg scan_box=261,255,391,321 size=700x355
2026-12-01 11:10:59 UTC  CROP  P55 P55_c03.jpg scan_box=1410,1996,1728,2123 size=700x280 on=page.jpg
2026-12-01 11:10:59 UTC  CROP  P15 P15_c01.jpg scan_box=790,633,1027,704 size=700x210
2026-12-01 11:10:59 UTC  CROP  P04 P04_c01.jpg scan_box=1354,261,1437,301 size=700x337
2026-12-01 11:10:59 UTC  CROP  P09 P09_c01.jpg scan_box=698,483,821,536 size=700x302
2026-12-01 11:10:59 UTC  CROP  P21 P21_c01.jpg scan_box=209,940,391,1015 size=700x288
2026-12-01 11:10:59 UTC  CROP  P34 P34_c01.jpg scan_box=1329,1324,1417,1378 size=700x430
2026-12-01 11:10:59 UTC  CROP  P45 P45_c01.jpg scan_box=311,1784,383,1845 size=700x593
2026-12-01 11:11:41 UTC  READINGS  places=57 letters=102 seen_sha256=138fc62129b5f5934f2ec5b95b86c19986852a153c50b682b22e29771725b6cc
2026-12-01 11:12:01 UTC  CROP  P07 P07_c01.jpg scan_box=716,411,1096,464 size=700x98
2026-12-01 11:12:01 UTC  CROP  P20 P20_c01.jpg scan_box=222,852,1043,909 size=700x49
2026-12-01 11:12:01 UTC  CROP  P27 P27_c01.jpg scan_box=1321,1104,1395,1147 size=700x407
2026-12-01 11:12:01 UTC  CROP  P29 P29_c02.jpg scan_box=843,1162,1032,1230 size=700x252
2026-12-01 11:12:01 UTC  CROP  P44 P44_c02.jpg scan_box=884,1717,954,1771 size=700x540
2026-12-01 11:12:01 UTC  CROP  P55 P55_c04.jpg scan_box=1461,1996,1579,2095 size=700x587 on=page.jpg
2026-12-01 11:12:01 UTC  CROP  P53 P53_c01.jpg scan_box=875,2025,1055,2077 size=700x202
2026-12-01 11:13:17 UTC  APPLY  places=57 changed=18 page_sha256=16f7e3818e365791b953b446c20b99b1e407c2b39a91cb6ff19db884e8e8b3cb answers_sha256=9862b421eb9380e0ea6a6a385b44628451b5e3440cbba6a22211603105df8aad unknown_commands=0
2026-12-01 11:13:52 UTC  APPLY-STOPPED  row P05: the braces of the reading '}$\varprojlim${' do not balance; mend the reading.
2026-12-01 11:14:27 UTC  APPLY  places=57 changed=18 page_sha256=8054a71c45c6e5d8e0bce03e7918bfbb5dd0a874cbe058a8cf423f5260ada040 answers_sha256=6a3667454becfc0f6a131f863ff1cd69c692fb8b7ff031790eae4665a582d91d unknown_commands=0
2026-12-01 11:14:47 UTC  DONE  all conditions hold
2026-12-01 11:53:04 UTC  DONE  all conditions hold
2026-12-01 11:55:06 UTC  APPLY-STOPPED  row P05: the braces of the reading '}$\varprojlim${' do not balance; mend the reading.
2026-12-01 11:57:39 UTC  APPLY  places=57 changed=18 page_sha256=2a04ce87a79d1954b8f949fb5a562838db57902e3ecb2aba879b19d4626dde75 answers_sha256=6a3667454becfc0f6a131f863ff1cd69c692fb8b7ff031790eae4665a582d91d unknown_commands=0
2026-12-01 11:58:12 UTC  DONE  all conditions hold
2026-12-01 11:58:13 UTC  DONE  all conditions hold
```
