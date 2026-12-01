# How the run worked: FIXA61_83_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA61_83_031

Page: cote 83, scan 31. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:05:02 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=0
2026-12-01 11:07:18 UTC  CROP  P01 P01_c01.jpg scan_box=1124,92,1224,157 size=700x455
2026-12-01 11:07:19 UTC  CROP  P03 P03_c01.jpg scan_box=872,215,991,289 size=700x435 on=G01
2026-12-01 11:07:20 UTC  CROP  P04 P04_c01.jpg scan_box=965,243,1061,308 size=700x474
2026-12-01 11:07:21 UTC  CROP  P05 P05_c01.jpg scan_box=1223,243,1321,315 size=700x514
2026-12-01 11:07:23 UTC  CROP  P06 P06_c01.jpg scan_box=719,386,929,482 size=700x320
2026-12-01 11:07:25 UTC  CROP  P07 P07_c01.jpg scan_box=600,596,912,661 size=700x146
2026-12-01 11:07:27 UTC  CROP  P08 P08_c01.jpg scan_box=312,671,563,731 size=700x167
2026-12-01 11:07:28 UTC  CROP  P09 P09_c01.jpg scan_box=221,674,599,797 size=700x228
2026-12-01 11:07:30 UTC  CROP  P10 P10_c01.jpg scan_box=731,713,812,777 size=700x553
2026-12-01 11:07:37 UTC  CROP  P11 P11_c01.jpg scan_box=1505,688,1581,771 size=641x700 on=G03
2026-12-01 11:07:37 UTC  CROP  P12 P12_c01.jpg scan_box=399,819,490,890 size=700x546
2026-12-01 11:07:38 UTC  CROP  P13 P13_c01.jpg scan_box=358,995,665,1174 size=700x408
2026-12-01 11:07:40 UTC  CROP  P13 P13_c02.jpg scan_box=1293,963,1592,1055 size=700x215
2026-12-01 11:07:40 UTC  CROP  P13 P13_c03.jpg scan_box=1093,1043,1353,1111 size=700x183
2026-12-01 11:07:41 UTC  CROP  P14 P14_c01.jpg scan_box=383,1192,445,1252 size=700x677
2026-12-01 11:07:46 UTC  CROP  P15 P15_c01.jpg scan_box=446,1240,741,1333 size=700x221
2026-12-01 11:07:47 UTC  CROP  P17 P17_c01.jpg scan_box=1310,1471,1524,1543 size=700x236
2026-12-01 11:07:50 UTC  CROP  P18 P18_c01.jpg scan_box=654,1583,814,1677 size=700x411
2026-12-01 11:07:51 UTC  CROP  P19 P19_c01.jpg scan_box=821,1744,998,1845 size=700x399
2026-12-01 11:07:52 UTC  CROP  P19 P19_c02.jpg scan_box=431,1783,607,1862 size=700x314
2026-12-01 11:07:52 UTC  CROP  P20 P20_c01.jpg scan_box=917,1849,1120,1934 size=700x293
2026-12-01 11:07:53 UTC  CROP  P21 P21_c01.jpg scan_box=1375,1839,1545,1925 size=700x354
2026-12-01 11:07:55 UTC  CROP  P22 P22_c01.jpg scan_box=395,2063,463,2131 size=700x700
2026-12-01 11:07:59 UTC  CROP  P24 P24_c01.jpg scan_box=1076,2035,1247,2106 size=700x291
2026-12-01 11:09:37 UTC  READINGS  places=24 letters=40 seen_sha256=dbf8995d5a76bc4f512f239341bc17c726ce819626f6e2222c1984b87130154c
2026-12-01 15:06:20 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=20
2026-12-01 15:06:20 UTC  READINGS  places=20 letters=33 seen_sha256=9e82056300cf84d964538759bfa660a318897996dba265c3f2b6fe2a24a78ad9
2026-12-01 15:07:17 UTC  CROP  P15 P15_c02.jpg scan_box=340,1237,750,1348 size=700x190 on=G03
2026-12-01 15:07:18 UTC  CROP  P17 P17_c02.jpg scan_box=1312,1459,1511,1545 size=700x303 on=G03
2026-12-01 15:07:20 UTC  CROP  P16 P16_c01.jpg scan_box=1273,1394,1360,1456 size=700x499 on=G03
2026-12-01 15:08:17 UTC  APPLY  places=20 changed=8 page_sha256=660b128ed9538e8c46633685e5d24f532ff6605e70ddb3f17934b58c789946e2 answers_sha256=05d7299fe589a1495d84a8ba30cc96aa7f8ff6b98c8432f886804c4b5bbdf865 unknown_commands=0
2026-12-01 15:08:35 UTC  DONE  all conditions hold
2026-12-01 15:44:06 UTC  DONE  all conditions hold
```
