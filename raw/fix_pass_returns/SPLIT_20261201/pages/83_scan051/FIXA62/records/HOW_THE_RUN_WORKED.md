# How the run worked: FIXA62_83_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA62_83_051

Page: cote 83, scan 51. Written by tools/done.py from out/progress.log, 2026-12-01 15:55:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:35:19 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=17
2026-12-01 15:35:41 UTC  CROP  P01 P01_c01.jpg scan_box=402,50,553,141 size=700x422
2026-12-01 15:35:42 UTC  CROP  P03 P03_c01.jpg scan_box=367,123,521,208 size=700x386
2026-12-01 15:35:42 UTC  CROP  P04 P04_c01.jpg scan_box=1149,112,1344,220 size=700x388
2026-12-01 15:35:43 UTC  CROP  P05 P05_c01.jpg scan_box=532,282,917,394 size=700x204
2026-12-01 15:35:46 UTC  CROP  P05 P05_c02.jpg scan_box=900,287,1363,393 size=700x160
2026-12-01 15:35:48 UTC  CROP  P07 P07_c01.jpg scan_box=816,546,1199,664 size=700x216
2026-12-01 15:35:49 UTC  CROP  P08 P08_c01.jpg scan_box=203,680,347,798 size=700x574
2026-12-01 15:35:51 UTC  CROP  P09 P09_c01.jpg scan_box=1113,631,1266,740 size=700x499
2026-12-01 15:35:53 UTC  CROP  P10 P10_c01.jpg scan_box=1371,625,1624,734 size=700x302
2026-12-01 15:35:54 UTC  CROP  P11 P11_c01.jpg scan_box=1013,717,1186,815 size=700x397
2026-12-01 15:35:56 UTC  CROP  P12 P12_c01.jpg scan_box=476,925,943,1043 size=700x177
2026-12-01 15:35:57 UTC  CROP  P13 P13_c01.jpg scan_box=767,1039,1145,1141 size=700x189
2026-12-01 15:35:58 UTC  CROP  P13 P13_c02.jpg scan_box=1163,1044,1554,1141 size=700x174
2026-12-01 15:36:00 UTC  CROP  P14 P14_c01.jpg scan_box=203,1178,354,1261 size=700x385
2026-12-01 15:36:01 UTC  CROP  P15 P15_c01.jpg scan_box=476,1141,816,1251 size=700x226
2026-12-01 15:36:03 UTC  CROP  P16 P16_c01.jpg scan_box=1122,1127,1555,1240 size=700x183
2026-12-01 15:36:04 UTC  CROP  P17 P17_c01.jpg scan_box=328,1306,630,1405 size=700x229
2026-12-01 15:36:05 UTC  CROP  P18 P18_c01.jpg scan_box=1347,1579,1555,1691 size=700x377
2026-12-01 15:36:06 UTC  CROP  P19 P19_c01.jpg scan_box=641,1793,893,1885 size=700x256
2026-12-01 15:36:07 UTC  CROP  P20 P20_c01.jpg scan_box=16,666,252,1048 size=432x700 on=G02
2026-12-01 15:36:41 UTC  CROP  P20 P20_c02.jpg scan_box=16,638,258,843 size=700x593 on=G02
2026-12-01 15:36:41 UTC  CROP  P20 P20_c03.jpg scan_box=18,794,254,1015 size=700x656 on=G02
2026-12-01 15:36:42 UTC  CROP  P17 P17_c02.jpg scan_box=338,1305,528,1404 size=700x365
2026-12-01 15:36:42 UTC  CROP  P17 P17_c03.jpg scan_box=472,1291,642,1382 size=700x375
2026-12-01 15:36:43 UTC  CROP  P15 P15_c02.jpg scan_box=478,1178,704,1260 size=700x254 on=G02
2026-12-01 15:36:43 UTC  CROP  P16 P16_c02.jpg scan_box=1207,1157,1408,1244 size=700x303 on=G03
2026-12-01 15:36:43 UTC  CROP  P13 P13_c03.jpg scan_box=658,1034,1059,1151 size=700x204 on=G02
2026-12-01 15:36:44 UTC  CROP  P04 P04_c02.jpg scan_box=1176,131,1312,203 size=700x371
2026-12-01 15:36:44 UTC  CROP  P05 P05_c03.jpg scan_box=1194,301,1343,363 size=700x291
2026-12-01 15:36:45 UTC  CROP  P07 P07_c02.jpg scan_box=379,559,790,658 size=700x169
2026-12-01 15:36:45 UTC  CROP  P16 P16_c03.jpg scan_box=1125,1139,1409,1258 size=700x293 on=G02
2026-12-01 15:37:28 UTC  READINGS  places=18 letters=27 seen_sha256=60b8c8848c2845455140feb15ba482be57022eed6601d438a4feb52fdc940b0d
2026-12-01 15:37:49 UTC  CROP  P13 P13_c04.jpg scan_box=652,1054,713,1147 size=459x700 on=G02
2026-12-01 15:37:52 UTC  CROP  P13 P13_c05.jpg scan_box=776,1058,925,1132 size=700x348 on=G02
2026-12-01 15:37:54 UTC  CROP  P13 P13_c06.jpg scan_box=977,1046,1141,1126 size=700x341 on=G02
2026-12-01 15:37:55 UTC  CROP  P12 P12_c02.jpg scan_box=806,934,895,1020 size=700x676 on=G02
2026-12-01 15:37:58 UTC  CROP  P03 P03_c02.jpg scan_box=396,138,476,210 size=700x630
2026-12-01 15:38:00 UTC  CROP  P15 P15_c03.jpg scan_box=587,1168,663,1244 size=700x700 on=G02
2026-12-01 15:38:01 UTC  CROP  P17 P17_c04.jpg scan_box=491,1298,626,1386 size=700x456
2026-12-01 15:38:03 UTC  CROP  P18 P18_c02.jpg scan_box=1360,1589,1563,1689 size=700x345
2026-12-01 15:38:04 UTC  CROP  P20 P20_c04.jpg scan_box=22,817,255,1054 size=688x700 on=G02
2026-12-01 15:39:40 UTC  APPLY  places=18 changed=6 page_sha256=5692bd09795fb853378623fcfdfc0e85a0674faf054ebbaf73c13231cc59d27f answers_sha256=5aa8b0a35bc2868ed18ab639c313cdfbae909efc8dd90b8e807902aad484ed49 unknown_commands=0
2026-12-01 15:39:40 UTC  DONE  all conditions hold
2026-12-01 15:55:13 UTC  DONE  all conditions hold
```
