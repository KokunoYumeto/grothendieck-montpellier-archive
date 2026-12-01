# How the run worked: FIXA09_43_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_054

Page: cote 43, scan 54. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 50 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:34:53 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=0
2026-12-01 10:35:36 UTC  CROP  P01 P01_c01.jpg scan_box=179,38,363,164 size=700x479 on=page
2026-12-01 10:35:36 UTC  CROP  P01 P01_c02.jpg scan_box=366,38,558,179 size=700x514 on=page
2026-12-01 10:35:37 UTC  CROP  P01 P01_c03.jpg scan_box=547,80,757,166 size=700x287
2026-12-01 10:35:37 UTC  CROP  P01 P01_c04.jpg scan_box=747,80,956,167 size=700x291
2026-12-01 10:35:49 UTC  CROP  P01 P01_c05.jpg scan_box=361,194,543,294 size=700x385
2026-12-01 10:35:49 UTC  CROP  P01 P01_c06.jpg scan_box=597,192,826,284 size=700x281
2026-12-01 10:35:49 UTC  CROP  P01 P01_c07.jpg scan_box=795,197,912,295 size=700x586
2026-12-01 10:35:50 UTC  CROP  P01 P01_c08.jpg scan_box=929,188,1091,302 size=700x493
2026-12-01 10:35:50 UTC  CROP  P01 P01_c09.jpg scan_box=1072,197,1228,306 size=700x489
2026-12-01 10:36:04 UTC  CROP  P02 P02_c01.jpg scan_box=198,351,443,481 size=700x371 on=page
2026-12-01 10:36:04 UTC  CROP  P02 P02_c02.jpg scan_box=500,355,626,470 size=700x639 on=page
2026-12-01 10:36:04 UTC  CROP  P03 P03_c01.jpg scan_box=279,755,393,853 size=700x602
2026-12-01 10:36:05 UTC  CROP  P04 P04_c01.jpg scan_box=1089,756,1240,826 size=700x325
2026-12-01 10:36:19 UTC  CROP  P05 P05_c01.jpg scan_box=846,862,955,920 size=700x372 on=G02
2026-12-01 10:36:19 UTC  CROP  P06 P06_c01.jpg scan_box=1089,860,1306,920 size=700x194 on=G02
2026-12-01 10:36:19 UTC  CROP  P07 P07_c01.jpg scan_box=488,916,668,1027 size=700x432 on=page
2026-12-01 10:36:19 UTC  CROP  P07 P07_c02.jpg scan_box=652,923,962,1027 size=700x235 on=page
2026-12-01 10:36:19 UTC  CROP  P07 P07_c03.jpg scan_box=557,1004,981,1073 size=700x114 on=page
2026-12-01 10:36:34 UTC  CROP  P08 P08_c01.jpg scan_box=1266,1090,1414,1184 size=700x445 on=G03
2026-12-01 10:36:34 UTC  CROP  P08 P08_c02.jpg scan_box=1394,1105,1521,1190 size=700x469 on=G03
2026-12-01 10:36:34 UTC  CROP  P09 P09_c01.jpg scan_box=610,1330,840,1434 size=700x317 on=G04
2026-12-01 10:36:34 UTC  CROP  P10 P10_c01.jpg scan_box=1235,1351,1349,1446 size=700x583 on=G04
2026-12-01 10:36:44 UTC  CROP  P11 P11_c01.jpg scan_box=620,1500,824,1576 size=700x261
2026-12-01 10:36:44 UTC  CROP  P11 P11_c02.jpg scan_box=832,1434,1039,1503 size=700x233
2026-12-01 10:36:44 UTC  CROP  P11 P11_c03.jpg scan_box=847,1494,993,1603 size=700x523
2026-12-01 10:36:44 UTC  CROP  P12 P12_c01.jpg scan_box=1060,1489,1156,1565 size=700x554
2026-12-01 10:36:44 UTC  CROP  P12 P12_c02.jpg scan_box=1155,1491,1294,1571 size=700x403
2026-12-01 10:37:05 UTC  CROP  P12 P12_c03.jpg scan_box=1265,1491,1350,1553 size=700x511
2026-12-01 10:37:05 UTC  CROP  P12 P12_c04.jpg scan_box=1359,1486,1467,1564 size=700x506
2026-12-01 10:37:05 UTC  CROP  P13 P13_c01.jpg scan_box=389,1606,687,1702 size=700x226
2026-12-01 10:37:05 UTC  CROP  P13 P13_c02.jpg scan_box=530,1622,677,1702 size=700x381
2026-12-01 10:37:32 UTC  CROP  P14 P14_c01.jpg scan_box=648,1724,774,1801 size=700x428
2026-12-01 10:37:32 UTC  CROP  P14 P14_c02.jpg scan_box=808,1693,905,1796 size=659x700
2026-12-01 10:37:33 UTC  CROP  P14 P14_c03.jpg scan_box=903,1681,1028,1771 size=700x504
2026-12-01 10:37:33 UTC  CROP  P14 P14_c04.jpg scan_box=1030,1690,1139,1798 size=700x694
2026-12-01 10:37:33 UTC  CROP  P15 P15_c01.jpg scan_box=628,1798,832,1896 size=700x336
2026-12-01 10:37:45 UTC  CROP  P16 P16_c01.jpg scan_box=1039,1801,1180,1881 size=700x397
2026-12-01 10:37:45 UTC  CROP  P16 P16_c02.jpg scan_box=1184,1794,1337,1878 size=700x384
2026-12-01 10:37:45 UTC  CROP  P17 P17_c01.jpg scan_box=547,1915,867,1995 size=700x175
2026-12-01 10:37:45 UTC  CROP  P18 P18_c01.jpg scan_box=697,1975,903,2069 size=700x319
2026-12-01 10:37:46 UTC  CROP  P18 P18_c02.jpg scan_box=925,1972,1144,2059 size=700x278
2026-12-01 10:38:02 UTC  CROP  P18 P18_c03.jpg scan_box=1141,1953,1313,2053 size=700x407
2026-12-01 10:38:02 UTC  CROP  P19 P19_c01.jpg scan_box=701,2056,1010,2134 size=700x177
2026-12-01 10:38:02 UTC  CROP  P19 P19_c02.jpg scan_box=715,2053,847,2127 size=700x392
2026-12-01 10:38:03 UTC  CROP  P19 P19_c03.jpg scan_box=842,2053,988,2127 size=700x355
2026-12-01 10:38:45 UTC  CROP  P12 P12_c05.jpg scan_box=1396,1489,1462,1554 size=700x689
2026-12-01 10:38:45 UTC  CROP  P16 P16_c03.jpg scan_box=1096,1813,1175,1876 size=700x558
2026-12-01 10:38:45 UTC  CROP  P18 P18_c04.jpg scan_box=1172,1990,1256,2039 size=700x408
2026-12-01 10:38:45 UTC  CROP  P18 P18_c05.jpg scan_box=1215,1988,1305,2045 size=700x443
2026-12-01 10:38:45 UTC  CROP  P19 P19_c04.jpg scan_box=496,2053,701,2136 size=700x283
2026-12-01 10:39:54 UTC  READINGS  places=19 letters=29 seen_sha256=2451879b5a07bf1170741a3ebdfc00d122a58146c82a8a290d2ad2eaaec30e86
2026-12-01 10:40:08 UTC  CROP  P02 P02_c03.jpg scan_box=339,377,439,477 size=700x700 on=page
2026-12-01 10:40:08 UTC  CROP  P11 P11_c04.jpg scan_box=353,1469,567,1567 size=700x321
2026-12-01 10:40:09 UTC  CROP  P11 P11_c05.jpg scan_box=693,1501,823,1567 size=700x355
2026-12-01 10:40:09 UTC  CROP  P13 P13_c03.jpg scan_box=571,1623,640,1686 size=700x639
2026-12-01 10:40:31 UTC  CROP  P11 P11_c06.jpg scan_box=521,1495,616,1562 size=700x494
2026-12-01 10:40:31 UTC  CROP  P13 P13_c04.jpg scan_box=723,1621,804,1687 size=700x570
2026-12-01 10:40:31 UTC  CROP  P13 P13_c05.jpg scan_box=960,1095,1172,1156 size=700x201 on=G03
2026-12-01 10:42:42 UTC  APPLY  places=19 changed=10 page_sha256=49c17bc3dcfbb8207e1a2233328cd0920bc15e6e8ba8de4679b196d6defe0399 answers_sha256=91db9c1aeaeb9b7fba1cde4492d21dfc398909d553840089d94ab3e6021d0108 unknown_commands=0
2026-12-01 10:43:31 UTC  APPLY  places=19 changed=10 page_sha256=4a4bcf3fc2993d74590cb8bd650c2d902c584cbac83649927190b09219247c16 answers_sha256=05b7d273bd15c3ff4d8dad4a7ee8efb7dcae0ab83b8f3ec1c4e9d9f04d9aeea5 unknown_commands=0
2026-12-01 10:43:59 UTC  DONE  all conditions hold
2026-12-01 10:44:09 UTC  DONE  all conditions hold
```
