# How the run worked: FIXA30_79_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_012

Page: cote 79, scan 12. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:32:35 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 15:33:18 UTC  CROP  P01 P01_c01.jpg scan_box=592,135,948,241 size=700x208
2026-12-01 15:33:18 UTC  CROP  P02 P02_c01.jpg scan_box=625,317,796,442 size=700x512
2026-12-01 15:33:18 UTC  CROP  P02 P02_c02.jpg scan_box=841,316,1060,442 size=700x403
2026-12-01 15:33:18 UTC  CROP  P02 P02_c03.jpg scan_box=1102,328,1288,412 size=700x316
2026-12-01 15:33:18 UTC  CROP  P02 P02_c04.jpg scan_box=1318,316,1509,412 size=700x352
2026-12-01 15:33:18 UTC  CROP  P03 P03_c01.jpg scan_box=674,465,839,540 size=700x318
2026-12-01 15:33:18 UTC  CROP  P04 P04_c01.jpg scan_box=1102,411,1244,508 size=700x478
2026-12-01 15:33:18 UTC  CROP  P05 P05_c01.jpg scan_box=1442,417,1640,493 size=700x269
2026-12-01 15:33:18 UTC  CROP  P06 P06_c01.jpg scan_box=534,656,866,789 size=700x280
2026-12-01 15:33:18 UTC  CROP  P06 P06_c02.jpg scan_box=882,651,1094,751 size=700x330
2026-12-01 15:33:18 UTC  CROP  P06 P06_c03.jpg scan_box=1108,627,1366,728 size=700x274
2026-12-01 15:33:19 UTC  CROP  P06 P06_c04.jpg scan_box=1354,620,1521,732 size=700x469
2026-12-01 15:33:19 UTC  CROP  P07 P07_c01.jpg scan_box=534,860,658,983 size=700x694
2026-12-01 15:33:19 UTC  CROP  P07 P07_c02.jpg scan_box=708,857,892,1011 size=700x586
2026-12-01 15:33:53 UTC  CROP  P08 P08_c01.jpg scan_box=573,1002,775,1120 size=700x409
2026-12-01 15:33:53 UTC  CROP  P10 P10_c01.jpg scan_box=692,1103,975,1206 size=700x255
2026-12-01 15:33:53 UTC  CROP  P12 P12_c01.jpg scan_box=307,1267,672,1380 size=700x217
2026-12-01 15:33:53 UTC  CROP  P13 P13_c01.jpg scan_box=1037,1208,1337,1328 size=700x280
2026-12-01 15:33:53 UTC  CROP  P13 P13_c02.jpg scan_box=1305,1178,1673,1313 size=700x257
2026-12-01 15:33:53 UTC  CROP  P14 P14_c01.jpg scan_box=569,1474,685,1559 size=700x513
2026-12-01 15:33:53 UTC  CROP  P14 P14_c02.jpg scan_box=733,1451,916,1618 size=700x639
2026-12-01 15:33:54 UTC  CROP  P15 P15_c01.jpg scan_box=551,1721,795,1830 size=700x313
2026-12-01 15:33:54 UTC  CROP  P15 P15_c02.jpg scan_box=945,1690,1212,1813 size=700x322
2026-12-01 15:33:54 UTC  CROP  P15 P15_c03.jpg scan_box=1204,1655,1633,1802 size=700x240
2026-12-01 15:33:54 UTC  CROP  P15 P15_c04.jpg scan_box=962,1825,1189,1929 size=700x321
2026-12-01 15:33:54 UTC  CROP  P15 P15_c05.jpg scan_box=1175,1813,1596,1927 size=700x190
2026-12-01 15:33:54 UTC  CROP  P15 P15_c06.jpg scan_box=1204,1897,1662,1989 size=700x141
2026-12-01 15:33:54 UTC  CROP  P15 P15_c07.jpg scan_box=844,1983,1125,2102 size=700x296
2026-12-01 15:33:54 UTC  CROP  P16 P16_c01.jpg scan_box=453,2163,750,2245 size=700x193
2026-12-01 15:33:54 UTC  CROP  P16 P16_c02.jpg scan_box=756,2138,1064,2226 size=700x200
2026-12-01 15:33:54 UTC  CROP  P17 P17_c01.jpg scan_box=259,2254,355,2340 size=700x627
2026-12-01 15:34:38 UTC  CROP  P10 P10_c02.jpg scan_box=699,1123,875,1211 size=700x350
2026-12-01 15:34:38 UTC  CROP  P10 P10_c03.jpg scan_box=882,1088,984,1182 size=700x645
2026-12-01 15:34:38 UTC  CROP  P02 P02_c05.jpg scan_box=1374,323,1476,400 size=700x528
2026-12-01 15:34:38 UTC  CROP  P13 P13_c03.jpg scan_box=1304,1204,1419,1304 size=700x609
2026-12-01 15:34:38 UTC  CROP  P13 P13_c04.jpg scan_box=1495,1100,1683,1407 size=429x700 on=page
2026-12-01 15:34:38 UTC  CROP  P17 P17_c02.jpg scan_box=278,2266,337,2333 size=616x700
2026-12-01 15:34:38 UTC  CROP  P15 P15_c08.jpg scan_box=1536,1652,1645,1791 size=549x700
2026-12-01 15:34:38 UTC  CROP  P02 P02_c06.jpg scan_box=868,327,927,446 size=347x700
2026-12-01 15:35:41 UTC  READINGS  places=15 letters=24 seen_sha256=e5b51d1c57e6097cec3d93446a27d011d1fa4280e71123be6bf3cd4a54cb83ce
2026-12-01 15:36:29 UTC  CROP  P13 P13_c05.jpg scan_box=366,1277,518,1383 size=700x488 on=G03
2026-12-01 15:36:29 UTC  CROP  P13 P13_c06.jpg scan_box=1041,1214,1171,1324 size=700x592 on=G03
2026-12-01 15:36:29 UTC  CROP  P13 P13_c07.jpg scan_box=1216,1894,1377,1985 size=700x396 on=G04
2026-12-01 15:37:46 UTC  APPLY  places=15 changed=9 page_sha256=2f0efcf069c4d3dae3c9efd45dfa0f3c010fb46c9d90385190a0c20e3db7a70a answers_sha256=e41446ac8bb28bb5f85da8c7c1eab9fabd0d6054109d781887b0ff4d1680b2a0 unknown_commands=0
2026-12-01 15:38:27 UTC  DONE  all conditions hold
2026-12-01 15:39:47 UTC  DONE  all conditions hold
```
