# How the run worked: FIXA39_79_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA39_79_093

Page: cote 79, scan 93. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:00:53 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=0
2026-12-01 11:04:38 UTC  CROP  P01 P01_c01.jpg scan_box=275,64,365,165 size=624x700
2026-12-01 11:04:44 UTC  CROP  P02 P02_c01.jpg scan_box=1198,220,1308,314 size=700x598
2026-12-01 11:04:52 UTC  CROP  P03 P03_c01.jpg scan_box=312,376,580,482 size=700x277 on=G03
2026-12-01 11:04:59 UTC  CROP  P04 P04_c01.jpg scan_box=1048,298,1625,388 size=700x109
2026-12-01 11:05:06 UTC  CROP  P05 P05_c01.jpg scan_box=1084,443,1292,555 size=700x377
2026-12-01 11:05:13 UTC  CROP  P06 P06_c01.jpg scan_box=1454,428,1638,528 size=700x380
2026-12-01 11:05:15 UTC  CROP  P07 P07_c01.jpg scan_box=468,567,676,652 size=700x286
2026-12-01 11:05:20 UTC  CROP  P08 P08_c01.jpg scan_box=793,532,948,617 size=700x384
2026-12-01 11:05:23 UTC  CROP  P09 P09_c01.jpg scan_box=1162,568,1561,696 size=700x225
2026-12-01 11:05:27 UTC  CROP  P09 P09_c02.jpg scan_box=1139,674,1536,759 size=700x150
2026-12-01 11:05:30 UTC  CROP  P10 P10_c01.jpg scan_box=1416,740,1491,805 size=700x607
2026-12-01 11:05:32 UTC  CROP  P11 P11_c01.jpg scan_box=643,817,1001,912 size=700x186
2026-12-01 11:05:33 UTC  CROP  P12 P12_c01.jpg scan_box=1351,812,1451,897 size=700x595
2026-12-01 11:05:35 UTC  CROP  P14 P14_c01.jpg scan_box=594,970,695,1040 size=700x485
2026-12-01 11:05:37 UTC  CROP  P16 P16_c01.jpg scan_box=417,1020,962,1091 size=700x91
2026-12-01 11:05:39 UTC  CROP  P17 P17_c01.jpg scan_box=519,1088,742,1161 size=700x229
2026-12-01 11:05:41 UTC  CROP  P18 P18_c01.jpg scan_box=910,1058,1125,1149 size=700x296
2026-12-01 11:05:43 UTC  CROP  P19 P19_c01.jpg scan_box=307,1135,757,1234 size=700x154
2026-12-01 11:05:44 UTC  CROP  P20 P20_c01.jpg scan_box=939,1160,1186,1255 size=700x269
2026-12-01 11:05:46 UTC  CROP  P21 P21_c01.jpg scan_box=623,1489,1076,1588 size=700x153
2026-12-01 11:05:47 UTC  CROP  P22 P22_c01.jpg scan_box=976,1600,1079,1689 size=700x605
2026-12-01 11:05:48 UTC  CROP  P23 P23_c01.jpg scan_box=1162,1596,1362,1694 size=700x343
2026-12-01 11:05:50 UTC  CROP  P24 P24_c01.jpg scan_box=1264,1776,1549,1875 size=700x243
2026-12-01 11:05:51 UTC  CROP  P25 P25_c01.jpg scan_box=1451,2108,1571,2171 size=700x368
2026-12-01 11:06:31 UTC  CROP  P10 P10_c02.jpg scan_box=1427,744,1516,813 size=700x543
2026-12-01 11:06:33 UTC  CROP  P08 P08_c02.jpg scan_box=991,541,1121,621 size=700x431
2026-12-01 11:07:08 UTC  READINGS  places=25 letters=37 seen_sha256=49193a14e16dc2588efd6509e06754ff98d93e5162b62c66671a4ab7820ba35d
2026-12-01 11:07:55 UTC  CROP  P21 P21_c02.jpg scan_box=324,1494,495,1584 size=700x368 on=G05
2026-12-01 11:07:58 UTC  CROP  P09 P09_c03.jpg scan_box=292,660,1055,798 size=700x127 on=G03
2026-12-01 11:09:50 UTC  APPLY  places=25 changed=6 page_sha256=a8afaea700996187426bac22a28c2878b5fe2f35f991feaf604d812de6a2cda4 answers_sha256=01896bab1f645c661c6c034b32cef525de6c9d94228c1910924e8ada73eff006 unknown_commands=0
2026-12-01 15:07:01 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=0
2026-12-01 15:07:55 UTC  READINGS  places=23 letters=33 seen_sha256=fe5e4c50e1734379b68f95cd8df0b7f00fd9a451f636051e702d76e2fb7cae26
2026-12-01 15:08:44 UTC  APPLY  places=23 changed=7 page_sha256=3c5a6ccd9e015295f8fecc226fac0a6079904da8aec4e3732121e5112dea6220 answers_sha256=71bff79b748bd638aef569752e94e9cd2dfd72880ffd589a91b39ce8d88e9351 unknown_commands=0
2026-12-01 15:08:44 UTC  DONE  all conditions hold
2026-12-01 15:43:49 UTC  DONE  all conditions hold
2026-12-01 15:45:49 UTC  DONE  all conditions hold
```
