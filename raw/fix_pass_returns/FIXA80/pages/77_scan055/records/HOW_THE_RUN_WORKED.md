# How the run worked: FIXA80_77_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA80_77_055

Page: cote 77, scan 55. Written by tools/done.py from out/progress.log, 2026-12-01 15:35:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:57:46 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=0
2026-12-01 10:59:07 UTC  CROP  P01 P01_c01.jpg scan_box=1587,160,1667,243 size=675x700
2026-12-01 10:59:10 UTC  CROP  P02 P02_c01.jpg scan_box=1062,243,1292,348 size=700x320
2026-12-01 10:59:15 UTC  CROP  P03 P03_c01.jpg scan_box=302,363,430,477 size=700x623
2026-12-01 10:59:20 UTC  CROP  P03 P03_c02.jpg scan_box=725,358,907,476 size=700x454
2026-12-01 10:59:23 UTC  CROP  P03 P03_c03.jpg scan_box=1017,364,1183,470 size=700x447
2026-12-01 10:59:27 UTC  CROP  P05 P05_c01.jpg scan_box=484,491,566,601 size=522x700 on=G02
2026-12-01 10:59:29 UTC  CROP  P05 P05_c02.jpg scan_box=602,479,854,603 size=700x344 on=G02
2026-12-01 10:59:31 UTC  CROP  P05 P05_c03.jpg scan_box=958,484,1231,596 size=700x287 on=G02
2026-12-01 10:59:32 UTC  CROP  P07 P07_c01.jpg scan_box=1161,722,1245,814 size=639x700
2026-12-01 10:59:34 UTC  CROP  P08 P08_c01.jpg scan_box=707,872,805,975 size=666x700
2026-12-01 10:59:37 UTC  CROP  P08 P08_c02.jpg scan_box=917,864,1065,975 size=700x525
2026-12-01 10:59:41 UTC  CROP  P09 P09_c01.jpg scan_box=750,1091,853,1219 size=563x700
2026-12-01 10:59:45 UTC  CROP  P10 P10_c01.jpg scan_box=1350,1078,1461,1187 size=700x687
2026-12-01 10:59:45 UTC  CROP  P18 P18_c01.jpg scan_box=869,1357,1123,1489 size=700x364
2026-12-01 10:59:45 UTC  CROP  P19 P19_c01.jpg scan_box=441,1596,626,1725 size=700x488
2026-12-01 10:59:45 UTC  CROP  P20 P20_c01.jpg scan_box=1176,1459,1346,1609 size=700x618
2026-12-01 10:59:46 UTC  CROP  P21 P21_c01.jpg scan_box=563,1645,987,1808 size=700x269
2026-12-01 10:59:46 UTC  CROP  P22 P22_c01.jpg scan_box=367,1797,887,1952 size=700x209
2026-12-01 10:59:46 UTC  CROP  P22 P22_c02.jpg scan_box=755,1752,1157,1911 size=700x277 on=G04
2026-12-01 10:59:46 UTC  CROP  P24 P24_c01.jpg scan_box=665,2059,901,2170 size=700x329
2026-12-01 10:59:46 UTC  CROP  P24 P24_c02.jpg scan_box=1041,2036,1326,2144 size=700x265
2026-12-01 10:59:46 UTC  CROP  P25 P25_c01.jpg scan_box=719,2178,801,2251 size=700x623
2026-12-01 10:59:46 UTC  CROP  P26 P26_c01.jpg scan_box=1420,2128,1520,2208 size=700x560
2026-12-01 10:59:46 UTC  CROP  P27 P27_c01.jpg scan_box=1283,2215,1390,2296 size=700x530
2026-12-01 10:59:46 UTC  CROP  P28 P28_c01.jpg scan_box=43,1149,295,1425 size=639x700 on=page.jpg
2026-12-01 10:59:46 UTC  CROP  P28 P28_c02.jpg scan_box=43,1345,335,1605 size=700x623 on=page.jpg
2026-12-01 10:59:48 UTC  CROP  P11 P11_c01.jpg scan_box=549,1250,803,1346 size=700x265
2026-12-01 10:59:55 UTC  CROP  P12 P12_c01.jpg scan_box=1411,1180,1652,1286 size=700x308
2026-12-01 10:59:58 UTC  CROP  P13 P13_c01.jpg scan_box=381,1372,518,1465 size=700x475
2026-12-01 11:00:00 UTC  CROP  P14 P14_c01.jpg scan_box=1357,1287,1448,1377 size=700x692
2026-12-01 11:00:01 UTC  CROP  P15 P15_c01.jpg scan_box=1513,1269,1631,1364 size=700x564
2026-12-01 11:00:11 UTC  CROP  P06 P06_c01.jpg scan_box=254,706,879,856 size=700x168
2026-12-01 11:00:12 UTC  CROP  P22 P22_c03.jpg scan_box=250,1848,738,2009 size=700x231 on=G04
2026-12-01 11:00:12 UTC  CROP  P22 P22_c04.jpg scan_box=714,1806,1154,1954 size=700x235 on=G04
2026-12-01 11:00:12 UTC  CROP  P22 P22_c05.jpg scan_box=1138,1805,1633,1938 size=700x188 on=G04
2026-12-01 11:00:12 UTC  CROP  P28 P28_c03.jpg scan_box=31,1125,331,1593 size=449x700 on=page.jpg
2026-12-01 11:01:08 UTC  READINGS  places=28 letters=44 seen_sha256=b9f1583a2d006ce64619a5f4b33916d63324d758c4b4908f4ceda70b554337d1
2026-12-01 11:02:06 UTC  CROP  P02 P02_c02.jpg scan_box=1299,239,1499,336 size=700x340
2026-12-01 11:02:06 UTC  CROP  P03 P03_c04.jpg scan_box=433,359,637,482 size=700x422
2026-12-01 11:02:06 UTC  CROP  P06 P06_c02.jpg scan_box=272,728,490,820 size=700x295
2026-12-01 11:02:06 UTC  CROP  P22 P22_c06.jpg scan_box=1053,1784,1303,1860 size=700x213 on=G04
2026-12-01 11:02:06 UTC  CROP  P22 P22_c07.jpg scan_box=1413,1858,1632,1922 size=700x205 on=G04
2026-12-01 11:02:07 UTC  CROP  P28 P28_c04.jpg scan_box=27,1133,315,1329 size=700x476 on=page.jpg
2026-12-01 11:05:21 UTC  APPLY  places=28 changed=7 page_sha256=d0d6949e13069ea0881478963b125064044384a6efb7f1a5c9afc47bc000ec35 answers_sha256=e8636241028d25721adf30bf7672f52c7e889958d04de3b16ae8e2f4b1338fc5 unknown_commands=0
2026-12-01 11:05:22 UTC  DONE  all conditions hold
2026-12-01 11:05:54 UTC  CROP  P19 P19_c02.jpg scan_box=415,1572,637,1722 size=700x473
2026-12-01 11:06:35 UTC  APPLY  places=28 changed=7 page_sha256=e045390723a7fcd7f6358f1105576c5590675dd3997b1ec31e771fc39a6c2f09 answers_sha256=674c8d7afc20a0316c8f4451c09c6b9d27ed55494a496c2d0933ce65c2d05749 unknown_commands=0
2026-12-01 11:06:36 UTC  DONE  all conditions hold
2026-12-01 15:32:54 UTC  DONE  all conditions hold
2026-12-01 15:35:25 UTC  DONE  all conditions hold
```
