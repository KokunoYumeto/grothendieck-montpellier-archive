# How the run worked: FIXA08_43_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_040

Page: cote 43, scan 40. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:11:56 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=0
2026-12-01 11:12:32 UTC  CROP  P01 P01_c01.jpg scan_box=386,46,472,138 size=654x700
2026-12-01 11:12:33 UTC  CROP  P01 P01_c02.jpg scan_box=566,40,815,178 size=700x388
2026-12-01 11:12:33 UTC  CROP  P01 P01_c03.jpg scan_box=905,42,1054,190 size=700x695
2026-12-01 11:12:33 UTC  CROP  P02 P02_c01.jpg scan_box=375,215,660,311 size=700x236
2026-12-01 11:12:34 UTC  CROP  P02 P02_c02.jpg scan_box=363,311,649,410 size=700x242
2026-12-01 11:12:34 UTC  CROP  P03 P03_c01.jpg scan_box=430,438,831,599 size=700x281 on=page.jpg
2026-12-01 11:12:35 UTC  CROP  P04 P04_c01.jpg scan_box=538,729,1031,846 size=700x166
2026-12-01 11:14:44 UTC  CROP  P02 P02_c03.jpg scan_box=789,243,1567,355 size=700x101 on=page.jpg
2026-12-01 11:14:45 UTC  CROP  P04 P04_c02.jpg scan_box=1488,731,1596,849 size=641x700
2026-12-01 11:14:45 UTC  CROP  P04 P04_c03.jpg scan_box=598,887,1058,973 size=700x131 on=G03
2026-12-01 11:14:46 UTC  CROP  P05 P05_c01.jpg scan_box=133,930,553,1102 size=700x287 on=page.jpg
2026-12-01 11:14:46 UTC  CROP  P06 P06_c01.jpg scan_box=1166,961,1475,1095 size=700x304
2026-12-01 11:14:47 UTC  CROP  P08 P08_c01.jpg scan_box=960,1117,1306,1206 size=700x180
2026-12-01 11:16:04 UTC  CROP  P09 P09_c01.jpg scan_box=506,1178,835,1315 size=700x291 on=page.jpg
2026-12-01 11:16:04 UTC  CROP  P09 P09_c02.jpg scan_box=838,1197,1163,1365 size=700x362 on=page.jpg
2026-12-01 11:16:05 UTC  CROP  P09 P09_c03.jpg scan_box=1166,1200,1532,1334 size=700x256 on=page.jpg
2026-12-01 11:16:05 UTC  CROP  P09 P09_c04.jpg scan_box=874,1356,1135,1511 size=700x416 on=G05
2026-12-01 11:16:06 UTC  CROP  P09 P09_c05.jpg scan_box=1211,1359,1360,1464 size=700x493 on=G05
2026-12-01 11:16:06 UTC  CROP  P09 P09_c06.jpg scan_box=1418,1355,1640,1492 size=700x432 on=G05
2026-12-01 11:16:16 UTC  CROP  P11 P11_c01.jpg scan_box=265,1506,660,1564 size=700x103
2026-12-01 11:16:16 UTC  CROP  P11 P11_c02.jpg scan_box=649,1510,1045,1572 size=700x110
2026-12-01 11:16:17 UTC  CROP  P12 P12_c01.jpg scan_box=1123,1486,1425,1569 size=700x192
2026-12-01 11:16:17 UTC  CROP  P13 P13_c01.jpg scan_box=438,1575,856,1695 size=700x201
2026-12-01 11:16:18 UTC  CROP  P13 P13_c02.jpg scan_box=1026,1578,1264,1667 size=700x262
2026-12-01 11:16:18 UTC  CROP  P13 P13_c03.jpg scan_box=1287,1577,1610,1783 size=700x446
2026-12-01 11:16:26 UTC  CROP  P14 P14_c01.jpg scan_box=436,1776,873,1889 size=700x181 on=G06
2026-12-01 11:16:27 UTC  CROP  P14 P14_c02.jpg scan_box=907,1739,1092,1867 size=700x484 on=G06
2026-12-01 11:16:28 UTC  CROP  P14 P14_c03.jpg scan_box=1008,1785,1307,1885 size=700x234 on=G06
2026-12-01 11:16:28 UTC  CROP  P15 P15_c01.jpg scan_box=209,1925,762,2097 size=700x218 on=page.jpg
2026-12-01 11:16:29 UTC  CROP  P15 P15_c02.jpg scan_box=754,1932,1235,2104 size=700x250 on=page.jpg
2026-12-01 11:16:29 UTC  CROP  P15 P15_c03.jpg scan_box=1231,1875,1651,2116 size=700x402 on=page.jpg
2026-12-01 11:16:43 UTC  CROP  P16 P16_c01.jpg scan_box=26,106,404,457 size=700x650 on=page.jpg
2026-12-01 11:16:43 UTC  CROP  P17 P17_c01.jpg scan_box=1322,45,1590,271 size=700x590 on=page.jpg
2026-12-01 11:16:44 UTC  CROP  P18 P18_c01.jpg scan_box=1071,480,1399,610 size=700x277 on=page.jpg
2026-12-01 11:16:44 UTC  CROP  P19 P19_c01.jpg scan_box=1204,1898,1513,2040 size=700x322 on=page.jpg
2026-12-01 11:16:45 UTC  CROP  P19 P19_c02.jpg scan_box=1288,1993,1628,2104 size=700x229 on=page.jpg
2026-12-01 11:17:58 UTC  CROP  P03 P03_c02.jpg scan_box=682,545,827,644 size=700x478 on=page.jpg
2026-12-01 11:17:59 UTC  CROP  P04 P04_c04.jpg scan_box=878,744,1025,866 size=700x581
2026-12-01 11:17:59 UTC  CROP  P04 P04_c05.jpg scan_box=860,887,1015,955 size=700x307 on=G03
2026-12-01 11:18:00 UTC  CROP  P07 P07_c01.jpg scan_box=274,1139,460,1207 size=700x256
2026-12-01 11:18:00 UTC  CROP  P10 P10_c01.jpg scan_box=299,1449,357,1500 size=700x616
2026-12-01 11:18:01 UTC  CROP  P15 P15_c04.jpg scan_box=701,1921,854,2055 size=700x613 on=page.jpg
2026-12-01 11:18:16 UTC  CROP  P18 P18_c02.jpg scan_box=1074,495,1227,606 size=700x508 on=page.jpg
2026-12-01 11:18:16 UTC  CROP  P18 P18_c03.jpg scan_box=1193,491,1395,625 size=700x464 on=page.jpg
2026-12-01 11:18:17 UTC  CROP  P04 P04_c06.jpg scan_box=551,747,603,801 size=674x700 on=G02
2026-12-01 11:18:17 UTC  CROP  P14 P14_c04.jpg scan_box=825,1776,867,1851 size=392x700 on=G06
2026-12-01 11:18:18 UTC  CROP  P19 P19_c03.jpg scan_box=1246,1948,1387,2059 size=700x551 on=page.jpg
2026-12-01 11:19:20 UTC  READINGS  places=19 letters=32 seen_sha256=05fa35629264ed1fd9376b4442980166c92af230059046140e34b3e78fc39613
2026-12-01 11:20:24 UTC  CROP  P04 P04_c07.jpg scan_box=541,728,1155,968 size=700x274 on=page.jpg
2026-12-01 11:20:25 UTC  CROP  P14 P14_c05.jpg scan_box=700,1773,872,1866 size=700x378 on=G06
2026-12-01 11:20:25 UTC  CROP  P18 P18_c04.jpg scan_box=1349,1902,1509,2021 size=700x521 on=page.jpg
2026-12-01 11:20:26 UTC  CROP  P18 P18_c05.jpg scan_box=1219,1974,1403,2059 size=700x323 on=page.jpg
2026-12-01 11:20:26 UTC  CROP  P17 P17_c02.jpg scan_box=1391,72,1521,233 size=565x700 on=page.jpg
2026-12-01 11:21:50 UTC  APPLY  places=19 changed=8 page_sha256=ed3b0e4c563d5e79091f0bdc084d03adb4c8da24cc502bf90b685ef90729aaf7 answers_sha256=308a90adb4e39af0617dabb910bdc0a587227b7ff33ecef83a40f3dbff4d963c unknown_commands=0
2026-12-01 11:23:11 UTC  DONE  all conditions hold
2026-12-01 11:23:22 UTC  DONE  all conditions hold
```
