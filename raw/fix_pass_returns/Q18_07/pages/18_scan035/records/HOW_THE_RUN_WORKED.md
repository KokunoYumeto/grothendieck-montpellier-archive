# How the run worked: Q18_07_18_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_07_18_035

Page: cote 18, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 28 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 9 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 30 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 25 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:24:13 UTC  PLACES  places=38 pictures=5 his=0 placed_by_map=41
2026-12-02 08:25:27 UTC  CROP  P01 P01_c01.jpg scan_box=669,341,843,412 size=700x286
2026-12-02 08:25:27 UTC  CROP  P02 P02_c01.jpg scan_box=395,424,621,496 size=700x223
2026-12-02 08:25:28 UTC  CROP  P03 P03_c01.jpg scan_box=713,422,987,482 size=700x153
2026-12-02 08:25:28 UTC  CROP  P05 P05_c01.jpg scan_box=758,511,1059,570 size=700x137
2026-12-02 08:25:28 UTC  CROP  P06 P06_c01.jpg scan_box=1363,512,1505,568 size=700x276
2026-12-02 08:25:28 UTC  CROP  P07 P07_c01.jpg scan_box=1504,519,1670,591 size=700x304
2026-12-02 08:25:28 UTC  CROP  P08 P08_c01.jpg scan_box=260,596,445,666 size=700x265
2026-12-02 08:25:28 UTC  CROP  P09 P09_c01.jpg scan_box=814,579,982,642 size=700x262
2026-12-02 08:25:28 UTC  CROP  P10 P10_c01.jpg scan_box=1249,548,1584,639 size=700x190
2026-12-02 08:25:29 UTC  CROP  P11 P11_c01.jpg scan_box=268,696,656,751 size=700x99
2026-12-02 08:25:29 UTC  CROP  P12 P12_c01.jpg scan_box=903,740,1121,813 size=700x234
2026-12-02 08:25:29 UTC  CROP  P13 P13_c01.jpg scan_box=487,846,598,898 size=700x328
2026-12-02 08:25:29 UTC  CROP  P16 P16_c01.jpg scan_box=886,1078,1400,1134 size=700x76
2026-12-02 08:25:29 UTC  CROP  P17 P17_c01.jpg scan_box=27,997,264,1063 size=700x195
2026-12-02 08:25:29 UTC  CROP  P17 P17_c02.jpg scan_box=305,996,655,1065 size=700x138
2026-12-02 08:25:29 UTC  CROP  P17 P17_c03.jpg scan_box=17,1163,404,1226 size=700x114
2026-12-02 08:25:30 UTC  CROP  P18 P18_c01.jpg scan_box=762,1248,996,1308 size=700x179
2026-12-02 08:25:30 UTC  CROP  P20 P20_c01.jpg scan_box=743,1329,892,1396 size=700x315
2026-12-02 08:25:30 UTC  CROP  P21 P21_c01.jpg scan_box=1275,1276,1668,1387 size=700x198
2026-12-02 08:25:30 UTC  CROP  P22 P22_c01.jpg scan_box=475,1422,757,1489 size=700x166
2026-12-02 08:25:30 UTC  CROP  P23 P23_c01.jpg scan_box=238,1517,534,1587 size=700x166
2026-12-02 08:25:30 UTC  CROP  P24 P24_c01.jpg scan_box=610,1510,912,1576 size=700x153
2026-12-02 08:25:30 UTC  CROP  P25 P25_c01.jpg scan_box=663,1592,874,1662 size=700x232
2026-12-02 08:25:31 UTC  CROP  P28 P28_c01.jpg scan_box=551,1685,772,1752 size=700x212
2026-12-02 08:25:31 UTC  CROP  P29 P29_c01.jpg scan_box=898,1657,1020,1722 size=700x373
2026-12-02 08:25:31 UTC  CROP  P30 P30_c01.jpg scan_box=383,1767,894,1851 size=700x115
2026-12-02 08:25:31 UTC  CROP  P31 P31_c01.jpg scan_box=970,1762,1057,1822 size=700x483
2026-12-02 08:25:31 UTC  CROP  P34 P34_c01.jpg scan_box=1301,1838,1543,1917 size=700x229
2026-12-02 08:25:31 UTC  CROP  P35 P35_c01.jpg scan_box=439,1935,689,2000 size=700x182
2026-12-02 08:25:31 UTC  CROP  P37 P37_c01.jpg scan_box=683,1981,800,2032 size=700x305
2026-12-02 08:25:32 UTC  CROP  P38 P38_c01.jpg scan_box=807,1983,848,2026 size=667x700
2026-12-02 08:25:32 UTC  CROP  P39 P39_c01.jpg scan_box=882,1967,1007,2019 size=700x291
2026-12-02 08:25:32 UTC  CROP  P40 P40_c01.jpg scan_box=1154,1958,1644,2027 size=700x99
2026-12-02 08:25:32 UTC  CROP  P41 P41_c01.jpg scan_box=1179,2045,1640,2143 size=700x149
2026-12-02 08:25:32 UTC  CROP  P43 P43_c01.jpg scan_box=8,992,668,1225 size=700x247 on=G02
2026-12-02 08:25:32 UTC  CROP  P44 P44_c01.jpg scan_box=673,2025,802,2094 size=700x374 on=G05
2026-12-02 08:26:22 UTC  CROP  P18 P18_c02.jpg scan_box=245,1261,372,1332 size=700x391
2026-12-02 08:26:22 UTC  CROP  P19 P19_c01.jpg scan_box=764,1214,1284,1319 size=700x141
2026-12-02 08:26:22 UTC  CROP  P17 P17_c04.jpg scan_box=155,1136,411,1223 size=700x238
2026-12-02 08:26:22 UTC  CROP  P40 P40_c02.jpg scan_box=1020,1956,1640,2023 size=700x76
2026-12-02 08:27:17 UTC  READINGS  places=38 letters=76 seen_sha256=e3677476326a7d02180bc39445e4ac1a06dfc31357ce1f008b07353cf3c9c117
2026-12-02 08:27:55 UTC  CROP  P21 P21_c02.jpg scan_box=1511,1282,1668,1348 size=700x294
2026-12-02 08:27:55 UTC  CROP  P40 P40_c03.jpg scan_box=1194,1960,1591,2023 size=700x111
2026-12-02 08:30:56 UTC  APPLY  places=38 changed=10 page_sha256=35e7a4b23ba1d538d6cc51670a494b98cb70f6ad3ae30965ef257781cdae9bf3 answers_sha256=4052197efd6b2ebbfd9168e0f8ebe43d9ad2506cd3d7d408b0b7f2bf48d0c131 unknown_commands=0
2026-12-02 08:30:56 UTC  DONE  all conditions hold
2026-12-02 08:47:50 UTC  APPLY  places=38 changed=10 page_sha256=35e7a4b23ba1d538d6cc51670a494b98cb70f6ad3ae30965ef257781cdae9bf3 answers_sha256=e814c14c968881fbf89b75f4bbc76986dab5b51f8122efd7ae7c13cb889cb15d unknown_commands=0
2026-12-02 08:47:51 UTC  DONE  all conditions hold
2026-12-02 08:50:33 UTC  APPLY  places=38 changed=10 page_sha256=826f3fd3fa1009b40a97585ce479438aebb9b2a9bc5404635b25fcaf244a48e4 answers_sha256=efc2047cf5c6516bbac76786a60797192eb156cd5355d921be8ae14ab51375b2 unknown_commands=0
2026-12-02 08:50:33 UTC  DONE  all conditions hold
2026-12-02 08:55:04 UTC  DONE  all conditions hold
```
