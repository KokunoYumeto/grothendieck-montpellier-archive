# How the run worked: FIXA102_78_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA102_78_127

Page: cote 78, scan 127. Written by tools/done.py from out/progress.log, 2026-12-01 11:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 54 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:03:33 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=0
2026-12-01 11:04:25 UTC  CROP  P01 P01_c01.jpg scan_box=246,73,342,168 size=700x693
2026-12-01 11:04:25 UTC  CROP  P02 P02_c01.jpg scan_box=471,48,595,177 size=673x700
2026-12-01 11:04:25 UTC  CROP  P02 P02_c02.jpg scan_box=600,44,742,128 size=700x414
2026-12-01 11:04:25 UTC  CROP  P03 P03_c01.jpg scan_box=832,49,981,130 size=700x381
2026-12-01 11:04:25 UTC  CROP  P04 P04_c01.jpg scan_box=346,179,439,277 size=664x700
2026-12-01 11:04:25 UTC  CROP  P04 P04_c02.jpg scan_box=382,275,594,376 size=700x333
2026-12-01 11:04:25 UTC  CROP  P04 P04_c03.jpg scan_box=900,265,1178,402 size=700x345 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P04 P04_c04.jpg scan_box=430,385,704,530 size=700x370 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P04 P04_c05.jpg scan_box=711,377,1126,526 size=700x251 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P04 P04_c06.jpg scan_box=1129,385,1395,538 size=700x403 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P04 P04_c07.jpg scan_box=1407,385,1677,542 size=700x407 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P04 P04_c08.jpg scan_box=1266,513,1657,675 size=700x290 on=page.jpg
2026-12-01 11:04:41 UTC  CROP  P05 P05_c01.jpg scan_box=222,671,366,787 size=700x564
2026-12-01 11:04:41 UTC  CROP  P06 P06_c01.jpg scan_box=399,675,601,787 size=700x388
2026-12-01 11:04:41 UTC  CROP  P07 P07_c01.jpg scan_box=613,674,1370,762 size=700x81
2026-12-01 11:04:41 UTC  CROP  P08 P08_c01.jpg scan_box=245,807,403,906 size=700x439
2026-12-01 11:04:41 UTC  CROP  P09 P09_c01.jpg scan_box=201,907,418,1052 size=700x468 on=page.jpg
2026-12-01 11:04:41 UTC  CROP  P10 P10_c01.jpg scan_box=213,1047,615,1205 size=700x275 on=page.jpg
2026-12-01 11:04:42 UTC  CROP  P10 P10_c02.jpg scan_box=587,1035,957,1193 size=700x299 on=page.jpg
2026-12-01 11:04:42 UTC  CROP  P10 P10_c03.jpg scan_box=944,1023,1291,1184 size=700x325 on=page.jpg
2026-12-01 11:04:42 UTC  CROP  P11 P11_c01.jpg scan_box=502,1196,1082,1321 size=700x151 on=page.jpg
2026-12-01 11:04:42 UTC  CROP  P11 P11_c02.jpg scan_box=482,1282,673,1446 size=700x601
2026-12-01 11:04:42 UTC  CROP  P11 P11_c03.jpg scan_box=692,1281,901,1403 size=700x409
2026-12-01 11:04:42 UTC  CROP  P11 P11_c04.jpg scan_box=1143,1270,1524,1412 size=700x261
2026-12-01 11:05:13 UTC  CROP  P07 P07_c02.jpg scan_box=716,695,947,750 size=700x167
2026-12-01 11:05:13 UTC  CROP  P07 P07_c03.jpg scan_box=948,669,1370,751 size=700x136
2026-12-01 11:05:13 UTC  CROP  P12 P12_c01.jpg scan_box=116,1433,281,1574 size=700x598 on=page.jpg
2026-12-01 11:05:13 UTC  CROP  P12 P12_c02.jpg scan_box=618,1446,735,1547 size=700x604
2026-12-01 11:05:13 UTC  CROP  P12 P12_c03.jpg scan_box=768,1460,1106,1541 size=700x168
2026-12-01 11:05:14 UTC  CROP  P13 P13_c01.jpg scan_box=231,1589,308,1667 size=691x700
2026-12-01 11:05:14 UTC  CROP  P14 P14_c01.jpg scan_box=1072,1557,1312,1695 size=700x402
2026-12-01 11:05:14 UTC  CROP  P15 P15_c01.jpg scan_box=335,1659,533,1731 size=700x255
2026-12-01 11:05:14 UTC  CROP  P16 P16_c01.jpg scan_box=520,1665,668,1740 size=700x355
2026-12-01 11:05:14 UTC  CROP  P17 P17_c01.jpg scan_box=657,1657,814,1743 size=700x383
2026-12-01 11:05:14 UTC  CROP  P18 P18_c01.jpg scan_box=394,1754,712,1891 size=700x302 on=page.jpg
2026-12-01 11:05:14 UTC  CROP  P18 P18_c02.jpg scan_box=695,1754,1017,1887 size=700x289 on=page.jpg
2026-12-01 11:05:14 UTC  CROP  P18 P18_c03.jpg scan_box=603,1843,836,1980 size=700x412 on=page.jpg
2026-12-01 11:05:14 UTC  CROP  P18 P18_c04.jpg scan_box=888,1847,1082,1976 size=700x465 on=page.jpg
2026-12-01 11:05:15 UTC  CROP  P18 P18_c05.jpg scan_box=1246,1746,1452,1996 size=577x700 on=page.jpg
2026-12-01 11:08:28 UTC  CROP  P18 P18_c06.jpg scan_box=787,1966,988,2091 size=700x435 on=G04
2026-12-01 11:08:29 UTC  CROP  P19 P19_c01.jpg scan_box=275,2081,447,2195 size=700x464 on=G05
2026-12-01 11:08:29 UTC  CROP  P19 P19_c02.jpg scan_box=427,2093,618,2200 size=700x392 on=G05
2026-12-01 11:08:29 UTC  CROP  P19 P19_c03.jpg scan_box=662,2079,792,2177 size=700x528 on=G05
2026-12-01 11:08:29 UTC  CROP  P19 P19_c04.jpg scan_box=793,2103,1015,2199 size=700x303 on=G05
2026-12-01 11:08:39 UTC  CROP  P19 P19_c05.jpg scan_box=1013,2058,1199,2178 size=700x452 on=G05
2026-12-01 11:08:39 UTC  CROP  P19 P19_c06.jpg scan_box=1195,2075,1373,2179 size=700x409 on=G05
2026-12-01 11:08:40 UTC  CROP  P19 P19_c07.jpg scan_box=276,2194,675,2279 size=700x149 on=G05
2026-12-01 11:08:40 UTC  CROP  P19 P19_c08.jpg scan_box=278,2270,751,2336 size=700x98 on=G05
2026-12-01 11:08:40 UTC  CROP  P19 P19_c09.jpg scan_box=955,2176,1058,2244 size=700x462 on=G05
2026-12-01 11:08:40 UTC  CROP  P20 P20_c01.jpg scan_box=1099,2154,1356,2246 size=700x251 on=G05
2026-12-01 11:08:49 UTC  CROP  P20 P20_c02.jpg scan_box=1066,2234,1264,2313 size=700x279 on=G05
2026-12-01 11:08:49 UTC  CROP  P20 P20_c03.jpg scan_box=858,2244,995,2321 size=700x393 on=G05
2026-12-01 11:08:49 UTC  CROP  P19 P19_c10.jpg scan_box=1564,2051,1681,2196 size=565x700 on=page.jpg
2026-12-01 11:08:49 UTC  CROP  P15 P15_c02.jpg scan_box=341,1662,539,1735 size=700x258 on=page.jpg
2026-12-01 11:09:50 UTC  READINGS  places=20 letters=34 seen_sha256=036eb51a1bd184f1f20c2e0956432ea60fc9ade8c67cedb9aa502031a5fbd14d
2026-12-01 11:10:29 UTC  CROP  P04 P04_c09.jpg scan_box=1387,574,1669,663 size=700x221 on=page.jpg
2026-12-01 11:10:29 UTC  CROP  P12 P12_c04.jpg scan_box=124,1457,261,1534 size=700x393 on=page.jpg
2026-12-01 11:10:29 UTC  CROP  P19 P19_c11.jpg scan_box=1194,2083,1411,2188 size=700x339 on=page.jpg
2026-12-01 11:10:29 UTC  CROP  P20 P20_c04.jpg scan_box=1105,2148,1363,2265 size=700x317 on=page.jpg
2026-12-01 11:10:29 UTC  CROP  P02 P02_c03.jpg scan_box=543,52,600,174 size=327x700
2026-12-01 11:10:29 UTC  CROP  P09 P09_c02.jpg scan_box=333,923,418,1036 size=527x700 on=page.jpg
2026-12-01 11:11:33 UTC  APPLY  places=20 changed=9 page_sha256=18d8cb51789e6cb8659420e306e7239f97d5f7bf6ce23592f7bf92c14ccba386 answers_sha256=b40d0ca9abcd55b9bd904dc2a7e95f81eb3b380d4e38a0bba3d3e93d66b8d868 unknown_commands=0
2026-12-01 11:12:10 UTC  DONE  all conditions hold
2026-12-01 11:28:56 UTC  DONE  all conditions hold
```
