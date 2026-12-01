# How the run worked: FIXA13_43_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_151

Page: cote 43, scan 151. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:40:15 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=23
2026-12-01 10:41:01 UTC  CROP  P01 P01_c01.jpg scan_box=864,198,1181,306 size=700x238
2026-12-01 10:41:01 UTC  CROP  P02 P02_c01.jpg scan_box=288,303,467,364 size=700x239
2026-12-01 10:41:01 UTC  CROP  P03 P03_c01.jpg scan_box=884,314,1041,371 size=700x254
2026-12-01 10:41:02 UTC  CROP  P05 P05_c01.jpg scan_box=1378,335,1471,399 size=700x482
2026-12-01 10:41:02 UTC  CROP  P05 P05_c02.jpg scan_box=1490,339,1652,409 size=700x302
2026-12-01 10:41:03 UTC  CROP  P07 P07_c01.jpg scan_box=1148,411,1378,514 size=700x313
2026-12-01 10:41:03 UTC  CROP  P10 P10_c01.jpg scan_box=538,1086,766,1190 size=700x319
2026-12-01 10:41:03 UTC  CROP  P10 P10_c02.jpg scan_box=1006,1125,1135,1190 size=700x353
2026-12-01 10:41:04 UTC  CROP  P10 P10_c03.jpg scan_box=1169,1086,1391,1190 size=700x328
2026-12-01 10:41:20 UTC  CROP  P08 P08_c01.jpg scan_box=627,888,696,961 size=662x700
2026-12-01 10:41:20 UTC  CROP  P09 P09_c01.jpg scan_box=1387,891,1630,963 size=700x207
2026-12-01 10:41:21 UTC  CROP  P11 P11_c01.jpg scan_box=543,1248,630,1304 size=700x451
2026-12-01 10:41:21 UTC  CROP  P12 P12_c01.jpg scan_box=683,1237,769,1319 size=700x667
2026-12-01 10:41:22 UTC  CROP  P13 P13_c01.jpg scan_box=1204,1237,1306,1319 size=700x563
2026-12-01 10:41:22 UTC  CROP  P14 P14_c01.jpg scan_box=1316,1238,1407,1315 size=700x592
2026-12-01 10:41:22 UTC  CROP  P15 P15_c01.jpg scan_box=693,1343,1188,1446 size=700x146
2026-12-01 10:41:23 UTC  CROP  P16 P16_c01.jpg scan_box=372,1469,488,1565 size=700x579
2026-12-01 10:41:23 UTC  CROP  P17 P17_c01.jpg scan_box=887,1426,1012,1539 size=700x633
2026-12-01 10:41:23 UTC  CROP  P18 P18_c01.jpg scan_box=549,1573,615,1647 size=624x700
2026-12-01 10:41:24 UTC  CROP  P19 P19_c01.jpg scan_box=1132,1555,1215,1633 size=700x658
2026-12-01 10:41:40 UTC  CROP  P20 P20_c01.jpg scan_box=344,1673,599,1770 size=700x266
2026-12-01 10:41:41 UTC  CROP  P20 P20_c02.jpg scan_box=660,1665,921,1763 size=700x263
2026-12-01 10:41:41 UTC  CROP  P21 P21_c01.jpg scan_box=799,1779,946,1875 size=700x457
2026-12-01 10:41:42 UTC  CROP  P21 P21_c02.jpg scan_box=968,1774,1226,1866 size=700x250
2026-12-01 10:41:42 UTC  CROP  P22 P22_c01.jpg scan_box=1472,1784,1643,1865 size=700x332
2026-12-01 10:41:42 UTC  CROP  P23 P23_c01.jpg scan_box=1432,1877,1502,1956 size=620x700
2026-12-01 10:41:43 UTC  CROP  P24 P24_c01.jpg scan_box=32,1538,380,1763 size=700x453
2026-12-01 10:41:43 UTC  CROP  P24 P24_c02.jpg scan_box=30,1740,377,1944 size=700x412
2026-12-01 10:41:44 UTC  CROP  P24 P24_c03.jpg scan_box=27,1896,379,2111 size=700x428
2026-12-01 10:42:30 UTC  READINGS  places=24 letters=38 seen_sha256=d7dc84b7aecc7a254163785b0976163ecb7ae6810c0091a7e5775948f6869b6a
2026-12-01 10:42:46 UTC  CROP  P15 P15_c02.jpg scan_box=803,1360,1172,1432 size=700x137
2026-12-01 10:42:46 UTC  CROP  P22 P22_c02.jpg scan_box=1246,1783,1643,1865 size=700x145
2026-12-01 10:42:47 UTC  CROP  P09 P09_c02.jpg scan_box=1373,866,1636,975 size=700x290
2026-12-01 10:42:47 UTC  CROP  P24 P24_c04.jpg scan_box=165,1540,378,1683 size=700x470
2026-12-01 10:42:48 UTC  CROP  P24 P24_c05.jpg scan_box=103,1917,332,2014 size=700x297
2026-12-01 10:44:08 UTC  APPLY  places=24 changed=11 page_sha256=182b05b1664a163ed79be0fcde44e3557a62cc6edffa87540065ba21961364ec answers_sha256=78c82acb55af34a5959f93fa27f8eb8499bba27b6ee823d7302c507a77a8191e unknown_commands=0
2026-12-01 10:44:32 UTC  DONE  all conditions hold
2026-12-01 11:25:41 UTC  DONE  all conditions hold
```
