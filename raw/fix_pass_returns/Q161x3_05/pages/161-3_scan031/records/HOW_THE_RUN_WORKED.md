# How the run worked: Q161x3_05_161-3_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_05_161-3_031

Page: cote 161-3, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 44 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

44 places listed.

| by choice | places |
|---|---|
| a letter | 28 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 28 |
| low | 2 |
| medium | 14 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 31 |
| kept, without a close-up | 1 |

Changed without a close-up: P33 (none (G03 x0.95)).

## The log

```
2026-12-02 08:34:56 UTC  PLACES  places=44 pictures=6 his=0 placed_by_map=63
2026-12-02 08:37:02 UTC  CROP  P02 P02_c01.jpg scan_box=356,182,436,266 size=667x700
2026-12-02 08:37:02 UTC  CROP  P03 P03_c01.jpg scan_box=583,152,780,274 size=700x434
2026-12-02 08:37:03 UTC  CROP  P04 P04_c01.jpg scan_box=760,248,895,351 size=700x534
2026-12-02 08:37:03 UTC  CROP  P05 P05_c01.jpg scan_box=1477,260,1718,354 size=700x273
2026-12-02 08:37:03 UTC  CROP  P07 P07_c01.jpg scan_box=324,342,549,396 size=700x168
2026-12-02 08:37:03 UTC  CROP  P08 P08_c01.jpg scan_box=769,341,951,424 size=700x319
2026-12-02 08:37:03 UTC  CROP  P09 P09_c01.jpg scan_box=938,346,1159,425 size=700x250
2026-12-02 08:37:04 UTC  CROP  P10 P10_c01.jpg scan_box=1273,334,1339,411 size=600x700
2026-12-02 08:37:04 UTC  CROP  P11 P11_c01.jpg scan_box=1364,355,1623,447 size=700x249
2026-12-02 08:37:04 UTC  CROP  P12 P12_c01.jpg scan_box=974,400,1090,471 size=700x428
2026-12-02 08:37:04 UTC  CROP  P13 P13_c01.jpg scan_box=1613,345,1717,486 size=516x700
2026-12-02 08:37:04 UTC  CROP  P14 P14_c01.jpg scan_box=1266,443,1425,516 size=700x321
2026-12-02 08:37:04 UTC  CROP  P15 P15_c01.jpg scan_box=1471,444,1642,519 size=700x307
2026-12-02 08:37:05 UTC  CROP  P19 P19_c01.jpg scan_box=1151,877,1350,964 size=700x306
2026-12-02 08:37:05 UTC  CROP  P20 P20_c01.jpg scan_box=1416,972,1534,1057 size=700x504
2026-12-02 08:37:05 UTC  CROP  P22 P22_c01.jpg scan_box=450,1048,521,1108 size=700x592
2026-12-02 08:37:05 UTC  CROP  P23 P23_c01.jpg scan_box=403,997,866,1060 size=700x95
2026-12-02 08:37:05 UTC  CROP  P26 P26_c01.jpg scan_box=1030,1091,1137,1151 size=700x393
2026-12-02 08:37:05 UTC  CROP  P27 P27_c01.jpg scan_box=1135,1089,1300,1160 size=700x301
2026-12-02 08:37:06 UTC  CROP  P29 P29_c01.jpg scan_box=1228,1146,1363,1217 size=700x368
2026-12-02 08:37:06 UTC  CROP  P31 P31_c01.jpg scan_box=1451,1210,1625,1291 size=700x326
2026-12-02 08:38:10 UTC  CROP  P32 P32_c01.jpg scan_box=555,1348,949,1463 size=700x204
2026-12-02 08:38:10 UTC  CROP  P32 P32_c02.jpg scan_box=1057,1345,1443,1470 size=700x227
2026-12-02 08:38:11 UTC  CROP  P34 P34_c01.jpg scan_box=668,1510,973,1615 size=700x241
2026-12-02 08:38:11 UTC  CROP  P34 P34_c02.jpg scan_box=1066,1499,1224,1601 size=700x452
2026-12-02 08:38:11 UTC  CROP  P35 P35_c01.jpg scan_box=959,1508,1067,1574 size=700x428
2026-12-02 08:38:11 UTC  CROP  P38 P38_c01.jpg scan_box=563,1734,691,1807 size=700x399
2026-12-02 08:38:12 UTC  CROP  P39 P39_c01.jpg scan_box=938,1663,1633,1757 size=700x95
2026-12-02 08:38:12 UTC  CROP  P40 P40_c01.jpg scan_box=548,1801,689,1884 size=700x412
2026-12-02 08:38:12 UTC  CROP  P41 P41_c01.jpg scan_box=598,1850,725,1928 size=700x430
2026-12-02 08:38:12 UTC  CROP  P42 P42_c01.jpg scan_box=968,1804,1647,1938 size=700x138
2026-12-02 08:38:12 UTC  CROP  P43 P43_c01.jpg scan_box=283,1918,1363,1985 size=700x43
2026-12-02 08:38:13 UTC  CROP  P44 P44_c01.jpg scan_box=509,1991,864,2066 size=700x148
2026-12-02 08:38:13 UTC  CROP  P45 P45_c01.jpg scan_box=1119,1991,1225,2042 size=700x337
2026-12-02 08:38:13 UTC  CROP  P50 P50_c01.jpg scan_box=924,2217,1103,2275 size=700x227
2026-12-02 08:38:13 UTC  CROP  P51 P51_c01.jpg scan_box=1271,2206,1381,2265 size=700x375
2026-12-02 08:38:13 UTC  CROP  P52 P52_c01.jpg scan_box=291,2273,429,2335 size=700x314
2026-12-02 08:38:14 UTC  CROP  P53 P53_c01.jpg scan_box=444,2279,523,2337 size=700x514
2026-12-02 08:38:14 UTC  CROP  P54 P54_c01.jpg scan_box=1190,2279,1359,2341 size=700x257
2026-12-02 08:38:14 UTC  CROP  P58 P58_c01.jpg scan_box=1224,2412,1383,2472 size=700x264
2026-12-02 08:38:14 UTC  CROP  P60 P60_c01.jpg scan_box=288,2557,463,2614 size=700x228
2026-12-02 08:38:15 UTC  CROP  P62 P62_c01.jpg scan_box=704,2691,880,2751 size=700x239
2026-12-02 08:38:15 UTC  CROP  P63 P63_c01.jpg scan_box=1289,2686,1432,2752 size=700x323
2026-12-02 08:38:15 UTC  CROP  P64 P64_c01.jpg scan_box=1094,2728,1445,2801 size=700x146
2026-12-02 08:38:15 UTC  CROP  P66 P66_c01.jpg scan_box=1166,172,1709,271 size=700x128 on=G01
2026-12-02 08:39:49 UTC  READINGS  places=44 letters=86 seen_sha256=ff047566a446b9cb5b670141e28e53cf522f6aace9d86eac836bfff84b5680cb
2026-12-02 08:41:22 UTC  CROP  P39 P39_c02.jpg scan_box=1231,1732,1691,1799 size=700x102
2026-12-02 08:41:22 UTC  CROP  P43 P43_c02.jpg scan_box=412,1923,669,1980 size=700x155
2026-12-02 08:41:22 UTC  CROP  P18 P18_c01.jpg scan_box=656,683,801,772 size=700x430
2026-12-02 08:41:22 UTC  CROP  P57 P57_c01.jpg scan_box=741,2379,1182,2474 size=700x151
2026-12-02 08:44:30 UTC  APPLY  places=44 changed=13 page_sha256=8f9b04f076f279b85cb45b9badda6427cd30ec180ec20c0e936c06c0c6cb4f9a answers_sha256=9d33e6556163e01152be8507c25ab38bb81ca7330ad71427aaa570cadfb26484 unknown_commands=0
2026-12-02 08:44:30 UTC  DONE  all conditions hold
2026-12-02 09:01:07 UTC  APPLY  places=44 changed=13 page_sha256=f96fc9cc47cc12ac9544e82757daae760dc45821f607e1bac661a51b5f0aca52 answers_sha256=5e9b1549926ef45a1f848cc9f3a0f88800eadd7f1e34f414825db71ccc7c8c35 unknown_commands=0
2026-12-02 09:01:07 UTC  DONE  all conditions hold
2026-12-02 09:02:08 UTC  DONE  all conditions hold
```
