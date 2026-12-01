# How the run worked: FIXA12_43_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_148

Page: cote 43, scan 148. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 8 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:47:03 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=0
2026-12-01 10:47:24 UTC  CROP  P05 P05_c01.jpg scan_box=509,288,619,385 size=700x617
2026-12-01 10:47:25 UTC  CROP  P05 P05_c02.jpg scan_box=1133,384,1230,474 size=700x649
2026-12-01 10:47:25 UTC  CROP  P12 P12_c01.jpg scan_box=1118,2022,1228,2116 size=700x598 on=G06
2026-12-01 10:47:26 UTC  CROP  P16 P16_c01.jpg scan_box=1318,875,1380,969 size=462x700 on=G03
2026-12-01 10:47:26 UTC  CROP  P16 P16_c02.jpg scan_box=1162,1200,1215,1279 size=470x700
2026-12-01 10:47:27 UTC  CROP  P16 P16_c03.jpg scan_box=680,794,735,883 size=433x700 on=G03
2026-12-01 10:47:41 UTC  CROP  P01 P01_c01.jpg scan_box=274,64,477,191 size=700x438 on=page.jpg
2026-12-01 10:47:42 UTC  CROP  P02 P02_c01.jpg scan_box=644,83,851,198 size=700x389 on=page.jpg
2026-12-01 10:47:42 UTC  CROP  P03 P03_c01.jpg scan_box=939,230,1029,296 size=700x513
2026-12-01 10:47:43 UTC  CROP  P04 P04_c01.jpg scan_box=1289,236,1386,306 size=700x505
2026-12-01 10:47:43 UTC  CROP  P04 P04_c02.jpg scan_box=240,306,481,355 size=700x142
2026-12-01 10:47:44 UTC  CROP  P06 P06_c01.jpg scan_box=160,335,389,465 size=700x397 on=page.jpg
2026-12-01 10:47:56 UTC  CROP  P07 P07_c01.jpg scan_box=496,482,629,553 size=700x374 on=G01
2026-12-01 10:47:57 UTC  CROP  P07 P07_c02.jpg scan_box=480,480,645,579 size=700x420 on=page.jpg
2026-12-01 10:47:57 UTC  CROP  P08 P08_c01.jpg scan_box=916,600,1103,675 size=700x281
2026-12-01 10:47:58 UTC  CROP  P08 P08_c02.jpg scan_box=1135,600,1413,677 size=700x194
2026-12-01 10:47:58 UTC  CROP  P09 P09_c01.jpg scan_box=703,671,934,763 size=700x279 on=G02
2026-12-01 10:47:59 UTC  CROP  P10 P10_c01.jpg scan_box=690,750,1091,889 size=700x243
2026-12-01 10:48:11 UTC  CROP  P10 P10_c02.jpg scan_box=1056,745,1565,873 size=700x176
2026-12-01 10:48:12 UTC  CROP  P11 P11_c01.jpg scan_box=1023,1020,1197,1090 size=700x282
2026-12-01 10:48:12 UTC  CROP  P11 P11_c02.jpg scan_box=995,964,1232,1082 size=700x349 on=page.jpg
2026-12-01 10:48:13 UTC  CROP  P12 P12_c02.jpg scan_box=258,1089,325,1187 size=479x700
2026-12-01 10:48:13 UTC  CROP  P13 P13_c01.jpg scan_box=351,1097,417,1171 size=624x700
2026-12-01 10:48:14 UTC  CROP  P14 P14_c01.jpg scan_box=759,1101,887,1177 size=700x416
2026-12-01 10:48:36 UTC  CROP  P15 P15_c01.jpg scan_box=1090,1099,1339,1181 size=700x231
2026-12-01 10:48:36 UTC  CROP  P16 P16_c04.jpg scan_box=919,1196,992,1299 size=496x700
2026-12-01 10:48:37 UTC  CROP  P17 P17_c01.jpg scan_box=1034,1189,1231,1290 size=700x359
2026-12-01 10:48:37 UTC  CROP  P18 P18_c01.jpg scan_box=675,1398,938,1536 size=700x367 on=page.jpg
2026-12-01 10:48:38 UTC  CROP  P19 P19_c01.jpg scan_box=1011,1448,1210,1510 size=700x218
2026-12-01 10:48:38 UTC  CROP  P20 P20_c01.jpg scan_box=1345,1505,1646,1612 size=700x249
2026-12-01 10:48:58 UTC  CROP  P19 P19_c02.jpg scan_box=949,1398,1102,1517 size=700x544 on=page.jpg
2026-12-01 10:48:59 UTC  CROP  P20 P20_c02.jpg scan_box=925,1836,1223,1947 size=700x261
2026-12-01 10:48:59 UTC  CROP  P21 P21_c01.jpg scan_box=1220,1637,1315,1725 size=700x648
2026-12-01 10:49:00 UTC  CROP  P22 P22_c01.jpg scan_box=1354,1701,1513,1797 size=700x423
2026-12-01 10:49:00 UTC  CROP  P23 P23_c01.jpg scan_box=1418,1878,1583,2012 size=700x568 on=page.jpg
2026-12-01 10:49:01 UTC  CROP  P10 P10_c03.jpg scan_box=696,747,966,874 size=700x329
2026-12-01 10:49:19 UTC  CROP  P22 P22_c02.jpg scan_box=1414,1703,1503,1798 size=656x700
2026-12-01 10:49:20 UTC  CROP  P05 P05_c03.jpg scan_box=222,297,579,387 size=700x176
2026-12-01 10:49:20 UTC  CROP  P19 P19_c03.jpg scan_box=964,1402,1220,1517 size=700x314 on=page.jpg
2026-12-01 10:49:21 UTC  CROP  P08 P08_c03.jpg scan_box=450,674,931,777 size=700x150 on=page.jpg
2026-12-01 10:49:58 UTC  READINGS  places=23 letters=36 seen_sha256=51f35d1809c0ebc0945ba511130ed8651f4d540ef1220b866de04688d369d549
2026-12-01 10:50:28 UTC  CROP  P04 P04_c03.jpg scan_box=364,305,482,354 size=700x291
2026-12-01 10:50:28 UTC  CROP  P20 P20_c03.jpg scan_box=741,385,860,484 size=700x582 on=G01
2026-12-01 10:50:29 UTC  CROP  P20 P20_c04.jpg scan_box=591,1101,689,1173 size=700x514 on=G04
2026-12-01 10:50:29 UTC  CROP  P10 P10_c04.jpg scan_box=1431,789,1547,853 size=700x386
2026-12-01 10:50:30 UTC  CROP  P11 P11_c03.jpg scan_box=406,392,484,433 size=700x368 on=G01
2026-12-01 10:51:27 UTC  APPLY  places=23 changed=11 page_sha256=cf32a2613059fcc734aeaad419a5fd3baff90fd9c8b435618fc8a2aa6d351640 answers_sha256=bf8a3842d44006ce9cf6339e9d8a8f9440e74d09b64d5b74433e50ba438cc46d unknown_commands=0
2026-12-01 10:51:48 UTC  DONE  all conditions hold
2026-12-01 11:08:06 UTC  DONE  all conditions hold
```
