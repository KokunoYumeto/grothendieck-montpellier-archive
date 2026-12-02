# How the run worked: Q82_10_82_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_10_82_053

Page: cote 82, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:22:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 6 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:21 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=35
2026-12-02 08:55:28 UTC  CROP  P02 P02_c01.jpg scan_box=871,279,1244,374 size=700x178
2026-12-02 08:55:28 UTC  CROP  P03 P03_c01.jpg scan_box=580,362,654,407 size=700x426
2026-12-02 08:55:28 UTC  CROP  P05 P05_c01.jpg scan_box=247,406,809,474 size=700x85
2026-12-02 08:55:29 UTC  CROP  P06 P06_c01.jpg scan_box=1079,450,1225,505 size=700x264
2026-12-02 08:55:29 UTC  CROP  P07 P07_c01.jpg scan_box=955,548,1096,621 size=700x362
2026-12-02 08:55:30 UTC  CROP  P08 P08_c01.jpg scan_box=1395,509,1640,609 size=700x286
2026-12-02 08:55:30 UTC  CROP  P09 P09_c01.jpg scan_box=310,633,803,743 size=700x156
2026-12-02 08:55:30 UTC  CROP  P11 P11_c01.jpg scan_box=314,851,507,941 size=700x326
2026-12-02 08:55:31 UTC  CROP  P12 P12_c01.jpg scan_box=638,844,856,935 size=700x292
2026-12-02 08:55:31 UTC  CROP  P13 P13_c01.jpg scan_box=919,838,1089,919 size=700x334
2026-12-02 08:55:32 UTC  CROP  P14 P14_c01.jpg scan_box=632,951,939,1023 size=700x164
2026-12-02 08:55:32 UTC  CROP  P15 P15_c01.jpg scan_box=491,1028,882,1115 size=700x156
2026-12-02 08:55:32 UTC  CROP  P16 P16_c01.jpg scan_box=1235,1108,1663,1182 size=700x121
2026-12-02 08:55:33 UTC  CROP  P17 P17_c01.jpg scan_box=792,1194,1007,1279 size=700x277
2026-12-02 08:55:33 UTC  CROP  P18 P18_c01.jpg scan_box=1069,1196,1285,1272 size=700x246
2026-12-02 08:55:34 UTC  CROP  P20 P20_c01.jpg scan_box=711,1290,832,1370 size=700x463
2026-12-02 08:55:34 UTC  CROP  P22 P22_c01.jpg scan_box=308,1408,399,1488 size=700x615
2026-12-02 08:55:35 UTC  CROP  P23 P23_c01.jpg scan_box=911,1385,1073,1490 size=700x454
2026-12-02 08:55:35 UTC  CROP  P25 P25_c01.jpg scan_box=309,1616,588,1722 size=700x266
2026-12-02 08:55:35 UTC  CROP  P26 P26_c01.jpg scan_box=766,1730,993,1807 size=700x237
2026-12-02 08:55:36 UTC  CROP  P27 P27_c01.jpg scan_box=728,1792,894,1898 size=700x447
2026-12-02 08:55:36 UTC  CROP  P28 P28_c01.jpg scan_box=819,1818,968,1904 size=700x404
2026-12-02 08:55:36 UTC  CROP  P30 P30_c01.jpg scan_box=333,1938,455,2005 size=700x384
2026-12-02 08:55:37 UTC  CROP  P31 P31_c01.jpg scan_box=639,1916,1077,2007 size=700x145
2026-12-02 08:55:37 UTC  CROP  P32 P32_c01.jpg scan_box=327,1998,738,2123 size=700x213
2026-12-02 08:55:38 UTC  CROP  P33 P33_c01.jpg scan_box=408,2093,638,2202 size=700x332
2026-12-02 08:55:38 UTC  CROP  P35 P35_c01.jpg scan_box=785,2188,1206,2348 size=700x266
2026-12-02 08:55:39 UTC  CROP  P35 P35_c02.jpg scan_box=1293,2154,1673,2341 size=700x344
2026-12-02 08:55:39 UTC  CROP  X01 X01_c01.jpg scan_box=1099,2116,1195,2181 size=700x474 on=G05
2026-12-02 08:56:43 UTC  CROP  P35 P35_c03.jpg scan_box=830,2279,1097,2354 size=700x197
2026-12-02 08:56:44 UTC  CROP  X02 X02_c01.jpg scan_box=1411,519,1525,600 size=700x497 on=G02
2026-12-02 08:57:35 UTC  READINGS  places=28 letters=54 seen_sha256=dba9e3ff7b1079d7eb651e7fdc72e28f37b64cd9c47edd4ad2815465665baade
2026-12-02 09:02:35 UTC  APPLY  places=28 changed=10 page_sha256=2dc5a167f61baeb17db5f2bd69551643d0d49c80a0f522af28f5584a7899769d answers_sha256=a80eee8acf3439464304ec49225b34c2e8456d28696808e5ff15a893b646160b unknown_commands=0
2026-12-02 09:02:35 UTC  DONE  all conditions hold
2026-12-02 09:20:44 UTC  APPLY  places=28 changed=10 page_sha256=2dc5a167f61baeb17db5f2bd69551643d0d49c80a0f522af28f5584a7899769d answers_sha256=6e575496fc8e11a4bf5089ba0d175a0af9dd1fccf5cba400e44f005cee36ee6b unknown_commands=0
2026-12-02 09:20:44 UTC  DONE  all conditions hold
2026-12-02 09:22:02 UTC  DONE  all conditions hold
```
