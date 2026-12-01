# How the run worked: FIXA41_79_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA41_79_113

Page: cote 79, scan 113. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:07:13 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=0
2026-12-01 11:09:01 UTC  CROP  P01 P01_c01.jpg scan_box=514,163,748,257 size=700x281
2026-12-01 11:09:01 UTC  CROP  P01 P01_c02.jpg scan_box=842,150,1241,247 size=700x170
2026-12-01 11:09:02 UTC  CROP  P02 P02_c01.jpg scan_box=814,287,881,355 size=690x700
2026-12-01 11:09:05 UTC  CROP  P03 P03_c01.jpg scan_box=1325,268,1537,359 size=700x300
2026-12-01 11:09:07 UTC  CROP  P04 P04_c01.jpg scan_box=1015,342,1254,433 size=700x267
2026-12-01 11:09:08 UTC  CROP  P05 P05_c01.jpg scan_box=316,469,444,565 size=700x525
2026-12-01 11:09:09 UTC  CROP  P06 P06_c01.jpg scan_box=1547,449,1633,533 size=700x684
2026-12-01 11:09:11 UTC  CROP  P07 P07_c01.jpg scan_box=730,554,931,643 size=700x310
2026-12-01 11:09:12 UTC  CROP  P08 P08_c01.jpg scan_box=1094,563,1226,635 size=700x382
2026-12-01 11:09:14 UTC  CROP  P09 P09_c01.jpg scan_box=615,692,741,776 size=700x467
2026-12-01 11:09:15 UTC  CROP  P10 P10_c01.jpg scan_box=798,804,959,893 size=700x387
2026-12-01 11:09:18 UTC  CROP  P11 P11_c01.jpg scan_box=423,1032,493,1106 size=662x700
2026-12-01 11:09:20 UTC  CROP  P12 P12_c01.jpg scan_box=1054,1027,1176,1101 size=700x425
2026-12-01 11:09:22 UTC  CROP  P13 P13_c01.jpg scan_box=1172,1103,1384,1198 size=700x314
2026-12-01 11:09:24 UTC  CROP  P14 P14_c01.jpg scan_box=1389,1107,1512,1182 size=700x427
2026-12-01 11:09:27 UTC  CROP  P15 P15_c01.jpg scan_box=920,1214,1016,1288 size=700x540
2026-12-01 11:09:29 UTC  CROP  P16 P16_c01.jpg scan_box=800,1323,890,1397 size=700x576
2026-12-01 11:09:30 UTC  CROP  P17 P17_c01.jpg scan_box=274,1556,459,1647 size=700x344
2026-12-01 11:09:32 UTC  CROP  P18 P18_c01.jpg scan_box=1472,1464,1660,1605 size=700x525
2026-12-01 11:09:36 UTC  CROP  P19 P19_c01.jpg scan_box=262,1683,346,1745 size=700x517
2026-12-01 11:09:39 UTC  CROP  P20 P20_c01.jpg scan_box=396,1663,532,1755 size=700x474
2026-12-01 11:09:41 UTC  CROP  P21 P21_c01.jpg scan_box=970,1654,1048,1715 size=700x547
2026-12-01 11:09:42 UTC  CROP  P22 P22_c01.jpg scan_box=1126,1640,1187,1712 size=593x700
2026-12-01 11:09:43 UTC  CROP  P23 P23_c01.jpg scan_box=277,1772,400,1851 size=700x450
2026-12-01 11:09:45 UTC  CROP  P24 P24_c01.jpg scan_box=635,1878,782,1980 size=700x486 on=G04
2026-12-01 11:09:47 UTC  CROP  P24 P24_c02.jpg scan_box=790,1868,1096,1971 size=700x236 on=G04
2026-12-01 11:09:49 UTC  CROP  P24 P24_c03.jpg scan_box=1221,1861,1417,1975 size=700x407 on=G04
2026-12-01 11:09:50 UTC  CROP  P24 P24_c04.jpg scan_box=280,1894,416,1967 size=700x376 on=G04
2026-12-01 11:09:52 UTC  CROP  P25 P25_c01.jpg scan_box=828,2051,1096,2128 size=700x201 on=G05
2026-12-01 11:09:53 UTC  CROP  P26 P26_c01.jpg scan_box=1515,2126,1671,2242 size=700x521 on=page.jpg
2026-12-01 11:09:55 UTC  CROP  P27 P27_c01.jpg scan_box=35,175,467,391 size=700x350 on=page.jpg
2026-12-01 11:09:57 UTC  CROP  P28 P28_c01.jpg scan_box=1320,1939,1663,2155 size=700x441 on=page.jpg
2026-12-01 15:06:20 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=22
2026-12-01 15:07:57 UTC  READINGS  places=24 letters=33 seen_sha256=32f9fab11720b9e2ce4a505dc88511016d78d42483730b49fc63053ae86fcd4e
2026-12-01 15:08:29 UTC  CROP  P17 P17_c02.jpg scan_box=267,1555,378,1686 size=593x700
2026-12-01 15:08:29 UTC  CROP  P26 P26_c02.jpg scan_box=1313,2109,1671,2295 size=700x364
2026-12-01 15:08:29 UTC  CROP  P27 P27_c02.jpg scan_box=27,155,506,371 size=700x316 on=page.jpg
2026-12-01 15:10:37 UTC  APPLY  places=24 changed=6 page_sha256=7f0c1f44f959369e3a9b525c9f956991cb0362c3eeab1095215acc089587ea50 answers_sha256=4dbd4967d7c025f7353d62f8dc5ffa83a9584a2a4d880db2345b3287a3a4bb06 unknown_commands=0
2026-12-01 15:10:53 UTC  DONE  all conditions hold
2026-12-01 15:43:45 UTC  DONE  all conditions hold
```
