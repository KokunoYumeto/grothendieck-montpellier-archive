# How the run worked: Q57_08_57_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_08_57_060

Page: cote 57, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 08:53:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 7 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 28 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 24 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:46:23 UTC  PLACES  places=38 pictures=7 his=0 placed_by_map=40
2026-12-03 08:48:02 UTC  CROP  P02 P02_c01.jpg scan_box=688,151,817,222 size=700x385
2026-12-03 08:48:02 UTC  CROP  P03 P03_c01.jpg scan_box=878,184,1293,237 size=700x89
2026-12-03 08:48:02 UTC  CROP  P04 P04_c01.jpg scan_box=249,256,393,293 size=700x180
2026-12-03 08:48:03 UTC  CROP  P05 P05_c01.jpg scan_box=258,288,548,327 size=700x94
2026-12-03 08:48:03 UTC  CROP  P06 P06_c01.jpg scan_box=1501,330,1678,395 size=700x257
2026-12-03 08:48:03 UTC  CROP  P07 P07_c01.jpg scan_box=424,396,554,454 size=700x312
2026-12-03 08:48:03 UTC  CROP  P08 P08_c01.jpg scan_box=915,399,1175,463 size=700x172
2026-12-03 08:48:03 UTC  CROP  P09 P09_c01.jpg scan_box=1264,401,1327,464 size=700x700
2026-12-03 08:48:03 UTC  CROP  P10 P10_c01.jpg scan_box=277,478,357,534 size=700x490
2026-12-03 08:48:04 UTC  CROP  P11 P11_c01.jpg scan_box=1323,476,1496,524 size=700x194
2026-12-03 08:48:04 UTC  CROP  P13 P13_c01.jpg scan_box=533,541,606,591 size=700x479
2026-12-03 08:48:04 UTC  CROP  P14 P14_c01.jpg scan_box=1354,537,1492,592 size=700x279
2026-12-03 08:48:04 UTC  CROP  P15 P15_c01.jpg scan_box=462,581,573,616 size=700x221
2026-12-03 08:48:04 UTC  CROP  P16 P16_c01.jpg scan_box=611,598,678,645 size=700x491
2026-12-03 08:48:04 UTC  CROP  P17 P17_c01.jpg scan_box=849,596,926,648 size=700x473
2026-12-03 08:48:04 UTC  CROP  P18 P18_c01.jpg scan_box=84,586,211,715 size=689x700
2026-12-03 08:48:05 UTC  CROP  P19 P19_c01.jpg scan_box=481,675,650,733 size=700x240
2026-12-03 08:48:05 UTC  CROP  P20 P20_c01.jpg scan_box=1221,677,1380,734 size=700x251
2026-12-03 08:48:05 UTC  CROP  P21 P21_c01.jpg scan_box=458,725,681,793 size=700x213
2026-12-03 08:48:05 UTC  CROP  P22 P22_c01.jpg scan_box=290,817,362,862 size=700x437
2026-12-03 08:48:05 UTC  CROP  P23 P23_c01.jpg scan_box=1251,871,1437,922 size=700x192
2026-12-03 08:48:05 UTC  CROP  P24 P24_c01.jpg scan_box=55,861,430,917 size=700x105 on=G03
2026-12-03 08:48:06 UTC  CROP  P25 P25_c01.jpg scan_box=868,1112,922,1158 size=700x596
2026-12-03 08:48:06 UTC  CROP  P26 P26_c01.jpg scan_box=1081,1108,1237,1171 size=700x283
2026-12-03 08:48:06 UTC  CROP  P27 P27_c01.jpg scan_box=630,1168,878,1229 size=700x172
2026-12-03 08:48:06 UTC  CROP  P28 P28_c01.jpg scan_box=939,1317,1106,1377 size=700x251
2026-12-03 08:48:06 UTC  CROP  P29 P29_c01.jpg scan_box=1157,1321,1314,1379 size=700x259
2026-12-03 08:48:06 UTC  CROP  P30 P30_c01.jpg scan_box=326,1386,502,1451 size=700x259
2026-12-03 08:48:07 UTC  CROP  P31 P31_c01.jpg scan_box=289,1512,569,1588 size=700x190
2026-12-03 08:48:07 UTC  CROP  P32 P32_c01.jpg scan_box=722,1526,814,1586 size=700x457
2026-12-03 08:48:07 UTC  CROP  P33 P33_c01.jpg scan_box=871,1598,1040,1658 size=700x249
2026-12-03 08:48:07 UTC  CROP  P34 P34_c01.jpg scan_box=1191,1723,1268,1781 size=700x527
2026-12-03 08:48:07 UTC  CROP  P35 P35_c01.jpg scan_box=534,1794,682,1860 size=700x312
2026-12-03 08:48:07 UTC  CROP  P36 P36_c01.jpg scan_box=876,1783,1112,1850 size=700x199
2026-12-03 08:48:07 UTC  CROP  P37 P37_c01.jpg scan_box=1111,1784,1661,1895 size=700x141
2026-12-03 08:48:08 UTC  CROP  P39 P39_c01.jpg scan_box=1452,1872,1656,1940 size=700x233
2026-12-03 08:48:08 UTC  CROP  P41 P41_c01.jpg scan_box=15,1337,501,1746 size=700x589 on=page.jpg
2026-12-03 08:48:08 UTC  CROP  P41 P41_c02.jpg scan_box=3,1669,348,1998 size=700x668 on=page.jpg
2026-12-03 08:50:43 UTC  READINGS  places=38 letters=76 seen_sha256=ee9d826ed13cded461764ebf06adc4284e2fe343182b8d89dfb7ab9fdb3f2571
2026-12-03 08:51:42 UTC  CROP  X01 X01_c01.jpg scan_box=346,1853,806,1937 size=700x128 on=G05
2026-12-03 08:51:42 UTC  CROP  P41 P41_c03.jpg scan_box=15,1436,455,1723 size=700x457 on=page.jpg
2026-12-03 08:51:42 UTC  CROP  P37 P37_c02.jpg scan_box=1443,1783,1591,1873 size=700x426
2026-12-03 08:53:56 UTC  APPLY  places=38 changed=14 page_sha256=86ef189a38592126c90610e0a5bd1fc32b858e9c4fcb5f740d295e9709339e85 answers_sha256=c464d0c61e4f18c533d951cbd0c2b68671d3bc0aacaa136e18dede5d9ae577b9 unknown_commands=0
2026-12-03 08:53:56 UTC  DONE  all conditions hold
```
