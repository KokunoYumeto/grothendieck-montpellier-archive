# How the run worked: Q29_24_29_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_24_29_160

Page: cote 29, scan 160. Written by tools/done.py from out/progress.log, 2026-12-03 12:23:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 13 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 24 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:15:45 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=29
2026-12-03 12:17:35 UTC  CROP  P05 P05_c01.jpg scan_box=1272,417,1412,495 size=700x390
2026-12-03 12:17:35 UTC  CROP  P06 P06_c01.jpg scan_box=353,482,585,594 size=700x338
2026-12-03 12:17:35 UTC  CROP  P07 P07_c01.jpg scan_box=1372,502,1515,575 size=700x357
2026-12-03 12:17:35 UTC  CROP  P08 P08_c01.jpg scan_box=499,557,883,706 size=700x272
2026-12-03 12:17:35 UTC  CROP  P09 P09_c01.jpg scan_box=909,545,1328,675 size=700x217
2026-12-03 12:17:35 UTC  CROP  P14 P14_c01.jpg scan_box=996,1095,1670,1217 size=700x127
2026-12-03 12:17:36 UTC  CROP  P15 P15_c01.jpg scan_box=647,1138,1384,1229 size=700x86 on=G03
2026-12-03 12:17:36 UTC  CROP  P16 P16_c01.jpg scan_box=1255,1174,1562,1258 size=700x192
2026-12-03 12:17:36 UTC  CROP  P18 P18_c01.jpg scan_box=1313,1275,1492,1351 size=700x297
2026-12-03 12:17:36 UTC  CROP  P19 P19_c01.jpg scan_box=728,1356,1127,1444 size=700x154
2026-12-03 12:17:36 UTC  CROP  P21 P21_c01.jpg scan_box=410,1679,770,1732 size=700x103
2026-12-03 12:17:36 UTC  CROP  P24 P24_c01.jpg scan_box=1407,1803,1644,1873 size=700x207
2026-12-03 12:17:36 UTC  CROP  P25 P25_c01.jpg scan_box=592,1899,740,1982 size=700x393
2026-12-03 12:17:37 UTC  CROP  P26 P26_c01.jpg scan_box=819,1995,947,2060 size=700x355
2026-12-03 12:17:37 UTC  CROP  P27 P27_c01.jpg scan_box=1102,1989,1369,2070 size=700x212
2026-12-03 12:17:37 UTC  CROP  P28 P28_c01.jpg scan_box=712,2056,932,2135 size=700x251
2026-12-03 12:17:37 UTC  CROP  P30 P30_c01.jpg scan_box=11,468,519,991 size=680x700
2026-12-03 12:17:37 UTC  CROP  P31 P31_c01.jpg scan_box=22,1101,313,1288 size=700x450
2026-12-03 12:17:37 UTC  CROP  P32 P32_c01.jpg scan_box=206,522,527,945 size=531x700
2026-12-03 12:17:38 UTC  CROP  P33 P33_c01.jpg scan_box=30,1112,309,1281 size=700x424
2026-12-03 12:18:25 UTC  CROP  P02 P02_c01.jpg scan_box=856,280,956,334 size=700x378
2026-12-03 12:18:26 UTC  CROP  P06 P06_c02.jpg scan_box=472,391,589,478 size=700x521
2026-12-03 12:18:26 UTC  CROP  P10 P10_c01.jpg scan_box=414,750,689,818 size=700x173
2026-12-03 12:18:26 UTC  CROP  P11 P11_c01.jpg scan_box=1221,847,1378,934 size=700x388
2026-12-03 12:18:26 UTC  CROP  P14 P14_c02.jpg scan_box=323,1105,750,1183 size=700x128
2026-12-03 12:18:26 UTC  CROP  P15 P15_c02.jpg scan_box=702,1159,1331,1213 size=700x60
2026-12-03 12:18:26 UTC  CROP  P20 P20_c01.jpg scan_box=851,1580,1036,1660 size=700x303
2026-12-03 12:18:27 UTC  CROP  P03 P03_c01.jpg scan_box=317,350,522,402 size=700x178
2026-12-03 12:18:27 UTC  CROP  P17 P17_c01.jpg scan_box=668,1287,793,1344 size=700x319
2026-12-03 12:18:27 UTC  CROP  P23 P23_c01.jpg scan_box=1500,1675,1659,1764 size=700x392
2026-12-03 12:19:42 UTC  READINGS  places=30 letters=59 seen_sha256=d064168d1edff001306359a2cc9861c40ca82bed0769bb3bdcfb583f79f94d06
2026-12-03 12:20:53 UTC  CROP  P10 P10_c02.jpg scan_box=1199,748,1291,821 size=700x555
2026-12-03 12:20:53 UTC  CROP  P29 P29_c01.jpg scan_box=1239,2050,1359,2137 size=700x508
2026-12-03 12:20:53 UTC  CROP  P30 P30_c02.jpg scan_box=129,506,538,1025 size=552x700
2026-12-03 12:20:53 UTC  CROP  P32 P32_c02.jpg scan_box=456,393,589,469 size=700x400 on=G02
2026-12-03 12:20:53 UTC  CROP  P33 P33_c02.jpg scan_box=727,1158,1350,1211 size=700x60 on=G03
2026-12-03 12:23:48 UTC  APPLY  places=30 changed=4 page_sha256=26688c1a44570322825ea5d065c260306546ac8ee8c113134c7c541681b23603 answers_sha256=4077228174fbe162ccaaf905e9856e0bac1feac94eb85bfc0415a6d09e5aec05 unknown_commands=0
2026-12-03 12:23:48 UTC  DONE  all conditions hold
```
