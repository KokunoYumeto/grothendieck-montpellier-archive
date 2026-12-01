# How the run worked: FIXA10_43_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_056

Page: cote 43, scan 56. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:01:17 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=0
2026-12-01 10:02:31 UTC  CROP  P01 P01_c01.jpg scan_box=276,74,357,145 size=700x614
2026-12-01 10:02:31 UTC  CROP  P02 P02_c01.jpg scan_box=385,87,530,153 size=700x319
2026-12-01 10:02:31 UTC  CROP  P03 P03_c01.jpg scan_box=1589,78,1680,160 size=700x631
2026-12-01 10:02:31 UTC  CROP  P05 P05_c01.jpg scan_box=1100,309,1185,367 size=700x478
2026-12-01 10:02:31 UTC  CROP  P06 P06_c01.jpg scan_box=1184,309,1423,374 size=700x190
2026-12-01 10:02:32 UTC  CROP  P06 P06_c02.jpg scan_box=1256,265,1471,328 size=700x205
2026-12-01 10:02:32 UTC  CROP  P10 P10_c01.jpg scan_box=673,556,812,607 size=700x257 on=G03
2026-12-01 10:02:32 UTC  CROP  P11 P11_c01.jpg scan_box=297,663,703,716 size=700x91 on=G03
2026-12-01 10:02:32 UTC  CROP  P12 P12_c01.jpg scan_box=1187,634,1283,713 size=700x576
2026-12-01 10:02:32 UTC  CROP  P13 P13_c01.jpg scan_box=918,735,1153,810 size=700x223
2026-12-01 10:02:32 UTC  CROP  P14 P14_c01.jpg scan_box=1389,757,1488,835 size=700x552
2026-12-01 10:02:32 UTC  CROP  P15 P15_c01.jpg scan_box=617,818,1227,990 size=700x197 on=page.jpg
2026-12-01 10:02:32 UTC  CROP  P15 P15_c02.jpg scan_box=609,937,876,1025 size=700x231 on=page.jpg
2026-12-01 10:02:32 UTC  CROP  P16 P16_c01.jpg scan_box=1258,889,1507,970 size=700x228
2026-12-01 10:02:32 UTC  CROP  P17 P17_c01.jpg scan_box=1255,1118,1462,1191 size=700x247
2026-12-01 10:02:51 UTC  CROP  P19 P19_c01.jpg scan_box=750,1203,857,1276 size=700x478
2026-12-01 10:02:51 UTC  CROP  P20 P20_c01.jpg scan_box=1064,1202,1173,1271 size=700x443
2026-12-01 10:02:51 UTC  CROP  P21 P21_c01.jpg scan_box=457,1300,1058,1385 size=700x99
2026-12-01 10:02:51 UTC  CROP  P22 P22_c01.jpg scan_box=1333,1295,1507,1373 size=700x314
2026-12-01 10:02:51 UTC  CROP  P23 P23_c01.jpg scan_box=553,1397,830,1488 size=700x230
2026-12-01 10:02:51 UTC  CROP  P24 P24_c01.jpg scan_box=784,1506,958,1584 size=700x314
2026-12-01 10:02:52 UTC  CROP  P24 P24_c02.jpg scan_box=1292,1427,1420,1538 size=700x607
2026-12-01 10:02:52 UTC  CROP  P25 P25_c01.jpg scan_box=1421,1496,1531,1574 size=700x496
2026-12-01 10:02:52 UTC  CROP  P26 P26_c01.jpg scan_box=51,1674,357,1828 size=700x352 on=G05
2026-12-01 10:02:52 UTC  CROP  P27 P27_c01.jpg scan_box=396,1711,573,1852 size=700x558 on=G05
2026-12-01 10:02:52 UTC  CROP  P28 P28_c01.jpg scan_box=257,1811,815,2037 size=700x284 on=G05
2026-12-01 10:02:52 UTC  CROP  P29 P29_c01.jpg scan_box=952,1657,1133,1714 size=700x220 on=G05
2026-12-01 10:02:52 UTC  CROP  P30 P30_c01.jpg scan_box=971,1762,1082,1810 size=700x303 on=G05
2026-12-01 10:02:52 UTC  CROP  P31 P31_c01.jpg scan_box=1021,1859,1183,1926 size=700x290 on=G05
2026-12-01 10:02:52 UTC  CROP  P31 P31_c02.jpg scan_box=1252,1847,1490,1927 size=700x235 on=G05
2026-12-01 10:02:52 UTC  CROP  P32 P32_c01.jpg scan_box=906,1964,1460,2062 size=700x124 on=G05
2026-12-01 10:02:52 UTC  CROP  P33 P33_c01.jpg scan_box=890,18,1306,88 size=700x118 on=G01
2026-12-01 10:02:53 UTC  CROP  P33 P33_c02.jpg scan_box=1283,30,1600,99 size=700x152 on=G01
2026-12-01 10:02:53 UTC  CROP  P34 P34_c01.jpg scan_box=45,511,287,619 size=700x312 on=G03
2026-12-01 10:02:53 UTC  CROP  P15 P15_c03.jpg scan_box=670,944,956,1067 size=700x301 on=page.jpg
2026-12-01 10:06:26 UTC  READINGS  places=34 letters=58 seen_sha256=078de92990709077cc85a76929818c475df20a820cd126bf4a74895d00730e9f
2026-12-01 10:08:03 UTC  APPLY  places=34 changed=13 page_sha256=ba3c87172e5e7b61b8152bd1e301c5307b952f2982d22ceefd7fc52c043df1fb answers_sha256=81ffac8e2923bab20412dbccf2178faddf8252c06091e2bca683d860f0a13803 unknown_commands=0
2026-12-01 10:08:19 UTC  APPLY  places=34 changed=14 page_sha256=1e7d152a3749ddfa7197620091400b676e780eb2c2ee6ccb0f7d4503c37283b0 answers_sha256=cd1231804f4977701eb31f09ce9374a45c0166d8323b28e5a90c3c44c049b797 unknown_commands=0
2026-12-01 10:08:20 UTC  DONE  all conditions hold
2026-12-01 10:52:38 UTC  DONE  all conditions hold
```
