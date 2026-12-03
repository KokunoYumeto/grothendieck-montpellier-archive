# How the run worked: Q46_01_46_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_01_46_053

Page: cote 46, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 12:03:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 12 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P06 (none (G01 x0.96)).

## The log

```
2026-12-03 11:55:52 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=27
2026-12-03 11:56:46 UTC  CROP  P01 P01_c01.jpg scan_box=664,117,949,212 size=700x233
2026-12-03 11:56:46 UTC  CROP  P02 P02_c01.jpg scan_box=986,130,1177,205 size=700x275
2026-12-03 11:56:47 UTC  CROP  P03 P03_c01.jpg scan_box=1101,217,1397,309 size=700x218
2026-12-03 11:56:47 UTC  CROP  P04 P04_c01.jpg scan_box=518,338,714,437 size=700x354
2026-12-03 11:56:47 UTC  CROP  P07 P07_c01.jpg scan_box=65,408,208,582 size=575x700 on=page.jpg
2026-12-03 11:56:47 UTC  CROP  P07 P07_c02.jpg scan_box=1408,425,1655,576 size=700x428
2026-12-03 11:56:47 UTC  CROP  P07 P07_c03.jpg scan_box=898,473,1035,549 size=700x388
2026-12-03 11:56:47 UTC  CROP  P08 P08_c01.jpg scan_box=555,734,842,823 size=700x217
2026-12-03 11:56:47 UTC  CROP  P09 P09_c01.jpg scan_box=1313,734,1540,827 size=700x287
2026-12-03 11:56:48 UTC  CROP  P10 P10_c01.jpg scan_box=1328,842,1566,911 size=700x203
2026-12-03 11:56:48 UTC  CROP  P11 P11_c01.jpg scan_box=1237,972,1493,1059 size=700x238
2026-12-03 11:56:48 UTC  CROP  P12 P12_c01.jpg scan_box=443,1084,503,1138 size=700x630
2026-12-03 11:56:48 UTC  CROP  P14 P14_c01.jpg scan_box=720,1222,1010,1292 size=700x169
2026-12-03 11:56:48 UTC  CROP  P15 P15_c01.jpg scan_box=776,1289,1171,1386 size=700x172
2026-12-03 11:56:48 UTC  CROP  P16 P16_c01.jpg scan_box=325,1412,585,1489 size=700x207
2026-12-03 11:56:48 UTC  CROP  P17 P17_c01.jpg scan_box=841,1396,939,1488 size=700x657
2026-12-03 11:56:49 UTC  CROP  P17 P17_c02.jpg scan_box=973,1404,1239,1510 size=700x279
2026-12-03 11:56:49 UTC  CROP  P18 P18_c01.jpg scan_box=315,1504,498,1582 size=700x298
2026-12-03 11:56:49 UTC  CROP  P19 P19_c01.jpg scan_box=335,1617,480,1680 size=700x304 on=G03
2026-12-03 11:56:49 UTC  CROP  P20 P20_c01.jpg scan_box=574,1553,924,1682 size=700x258
2026-12-03 11:56:49 UTC  CROP  P20 P20_c02.jpg scan_box=734,1781,910,1868 size=700x346
2026-12-03 11:56:49 UTC  CROP  P21 P21_c01.jpg scan_box=379,1838,723,1944 size=700x216
2026-12-03 11:56:49 UTC  CROP  P22 P22_c01.jpg scan_box=1263,1848,1525,1929 size=700x216
2026-12-03 11:56:49 UTC  CROP  P23 P23_c01.jpg scan_box=363,2040,476,2117 size=700x477
2026-12-03 11:56:50 UTC  CROP  P24 P24_c01.jpg scan_box=582,1933,1083,2050 size=700x163
2026-12-03 11:56:50 UTC  CROP  P25 P25_c01.jpg scan_box=493,2032,767,2117 size=700x217
2026-12-03 11:56:50 UTC  CROP  P26 P26_c01.jpg scan_box=544,2111,734,2167 size=700x206
2026-12-03 11:56:50 UTC  CROP  P27 P27_c01.jpg scan_box=769,2106,1219,2168 size=700x96
2026-12-03 11:56:50 UTC  CROP  P28 P28_c01.jpg scan_box=580,1160,675,1239 size=700x582 on=G02
2026-12-03 11:56:50 UTC  CROP  P29 P29_c01.jpg scan_box=39,1760,486,2150 size=700x611 on=G04
2026-12-03 11:58:22 UTC  READINGS  places=27 letters=48 seen_sha256=225a015246596a6ecf5f5886d1f081839679e9acdfc01ab182dd04c28c27d48e
2026-12-03 11:59:26 UTC  CROP  P22 P22_c02.jpg scan_box=1172,1851,1535,1934 size=700x160
2026-12-03 11:59:26 UTC  CROP  P23 P23_c02.jpg scan_box=336,1972,513,2039 size=700x265
2026-12-03 12:03:24 UTC  APPLY  places=27 changed=23 page_sha256=3d45d8583ca5a819cc4f72bdd46442f13ddb14d6fac3e9c3b7dea85584ff802e answers_sha256=bfaeb74751e6de54cd457e97fcd43dbdc5fede1c9dbbb6053c3cc1f93fd9b175 unknown_commands=0
2026-12-03 12:03:24 UTC  DONE  all conditions hold
```
