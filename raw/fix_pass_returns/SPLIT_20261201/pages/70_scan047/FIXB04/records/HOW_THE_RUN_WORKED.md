# How the run worked: FIXB04_70_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_047

Page: cote 70, scan 47. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:38:28 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=22
2026-12-01 15:38:48 UTC  CROP  P01 P01_c01.jpg scan_box=1012,71,1388,172 size=700x188
2026-12-01 15:38:49 UTC  CROP  P01 P01_c02.jpg scan_box=1316,15,1541,169 size=700x479
2026-12-01 15:38:50 UTC  CROP  P01 P01_c03.jpg scan_box=838,168,1345,254 size=700x119
2026-12-01 15:38:51 UTC  CROP  P02 P02_c01.jpg scan_box=553,261,1120,386 size=700x154
2026-12-01 15:38:52 UTC  CROP  P02 P02_c02.jpg scan_box=1071,273,1465,385 size=700x199
2026-12-01 15:38:52 UTC  CROP  P03 P03_c01.jpg scan_box=239,393,375,490 size=700x499
2026-12-01 15:39:07 UTC  CROP  P01 P01_c04.jpg scan_box=834,169,1085,243 size=700x206
2026-12-01 15:39:08 UTC  CROP  P04 P04_c01.jpg scan_box=452,391,1014,514 size=700x153
2026-12-01 15:39:09 UTC  CROP  P04 P04_c02.jpg scan_box=1122,391,1660,497 size=700x138
2026-12-01 15:39:10 UTC  CROP  P05 P05_c01.jpg scan_box=233,531,951,644 size=700x110
2026-12-01 15:39:11 UTC  CROP  P05 P05_c02.jpg scan_box=1085,515,1595,645 size=700x178
2026-12-01 15:39:11 UTC  CROP  P05 P05_c03.jpg scan_box=236,651,602,764 size=700x216
2026-12-01 15:39:12 UTC  CROP  P06 P06_c01.jpg scan_box=545,758,939,949 size=700x339
2026-12-01 15:39:22 UTC  CROP  P06 P06_c02.jpg scan_box=781,859,1050,954 size=700x247
2026-12-01 15:39:22 UTC  CROP  P07 P07_c01.jpg scan_box=1431,1059,1670,1188 size=700x378
2026-12-01 15:39:23 UTC  CROP  P07 P07_c02.jpg scan_box=246,1175,1049,1317 size=700x124
2026-12-01 15:39:23 UTC  CROP  P08 P08_c01.jpg scan_box=770,1398,1137,1532 size=700x256
2026-12-01 15:39:23 UTC  CROP  P09 P09_c01.jpg scan_box=1095,1324,1375,1495 size=700x428
2026-12-01 15:39:24 UTC  CROP  P10 P10_c01.jpg scan_box=1200,1405,1559,1536 size=700x255
2026-12-01 15:39:38 UTC  CROP  P11 P11_c01.jpg scan_box=856,1521,992,1603 size=700x422
2026-12-01 15:39:39 UTC  CROP  P12 P12_c01.jpg scan_box=989,1520,1415,1604 size=700x138
2026-12-01 15:39:39 UTC  CROP  P13 P13_c01.jpg scan_box=262,1614,415,1770 size=687x700
2026-12-01 15:39:39 UTC  CROP  P14 P14_c01.jpg scan_box=1212,1600,1512,1709 size=700x254
2026-12-01 15:39:39 UTC  CROP  P15 P15_c01.jpg scan_box=551,1763,681,1848 size=700x458
2026-12-01 15:39:40 UTC  CROP  P16 P16_c01.jpg scan_box=822,1742,966,1843 size=700x491
2026-12-01 15:39:40 UTC  CROP  P17 P17_c01.jpg scan_box=1104,1716,1624,1821 size=700x141
2026-12-01 15:40:01 UTC  CROP  P14 P14_c02.jpg scan_box=1394,1588,1511,1704 size=700x694
2026-12-01 15:40:02 UTC  CROP  P15 P15_c02.jpg scan_box=262,1756,695,1843 size=700x141
2026-12-01 15:40:02 UTC  CROP  P17 P17_c02.jpg scan_box=1256,1704,1421,1823 size=700x505
2026-12-01 15:40:02 UTC  CROP  P18 P18_c01.jpg scan_box=744,1823,1141,1949 size=700x222
2026-12-01 15:40:03 UTC  CROP  P19 P19_c01.jpg scan_box=1471,1869,1670,1958 size=700x313
2026-12-01 15:40:03 UTC  CROP  P20 P20_c01.jpg scan_box=940,1969,1051,2095 size=617x700
2026-12-01 15:40:03 UTC  CROP  P21 P21_c01.jpg scan_box=1257,1954,1356,2063 size=636x700
2026-12-01 15:40:03 UTC  CROP  P23 P23_c01.jpg scan_box=948,2238,1134,2327 size=700x335
2026-12-01 15:40:37 UTC  CROP  P15 P15_c03.jpg scan_box=503,1756,692,1831 size=700x278
2026-12-01 15:40:37 UTC  CROP  P13 P13_c02.jpg scan_box=352,1606,445,1714 size=603x700
2026-12-01 15:40:38 UTC  CROP  P23 P23_c02.jpg scan_box=934,2234,1019,2322 size=676x700
2026-12-01 15:40:38 UTC  CROP  P01 P01_c05.jpg scan_box=544,56,1033,158 size=700x146
2026-12-01 15:40:41 UTC  CROP  P07 P07_c03.jpg scan_box=249,1330,560,1393 size=700x142
2026-12-01 15:40:43 UTC  CROP  P18 P18_c02.jpg scan_box=692,1820,1130,1895 size=700x120
2026-12-01 15:41:41 UTC  READINGS  places=22 letters=38 seen_sha256=d0af2ade34a267485404ca1c0ca6631121d914d160e1248de77629c8fada6401
2026-12-01 15:41:58 UTC  CROP  P01 P01_c06.jpg scan_box=246,163,841,261 size=700x115
2026-12-01 15:42:00 UTC  CROP  P01 P01_c07.jpg scan_box=523,168,793,259 size=700x236
2026-12-01 15:42:02 UTC  CROP  P01 P01_c08.jpg scan_box=611,172,785,258 size=700x346
2026-12-01 15:42:05 UTC  CROP  P07 P07_c04.jpg scan_box=1073,1000,1552,1083 size=700x121
2026-12-01 15:42:07 UTC  CROP  P07 P07_c05.jpg scan_box=1117,973,1662,1079 size=700x136
2026-12-01 15:42:09 UTC  CROP  P07 P07_c06.jpg scan_box=311,958,999,1083 size=700x127
2026-12-01 15:43:09 UTC  CROP  P14 P14_c03.jpg scan_box=1407,1593,1500,1704 size=586x700
2026-12-01 15:43:12 UTC  CROP  P23 P23_c03.jpg scan_box=1013,2245,1276,2331 size=700x229
2026-12-01 15:43:13 UTC  CROP  P15 P15_c04.jpg scan_box=472,1759,681,1844 size=700x285
2026-12-01 15:43:14 UTC  CROP  P13 P13_c03.jpg scan_box=271,1632,415,1762 size=700x632
2026-12-01 15:43:17 UTC  CROP  P17 P17_c03.jpg scan_box=1284,1718,1441,1812 size=700x419
2026-12-01 15:44:59 UTC  APPLY  places=22 changed=9 page_sha256=e0b619e491dfe805f0cd12198251c8763f060753b7a9a2a5bca4fc0e8f0caa2b answers_sha256=2887b51d7fdc5ecedb480086565c08817fa6917086289221a22612944280e0ed unknown_commands=0
2026-12-01 15:45:25 UTC  DONE  all conditions hold
2026-12-01 15:49:21 UTC  DONE  all conditions hold
```
