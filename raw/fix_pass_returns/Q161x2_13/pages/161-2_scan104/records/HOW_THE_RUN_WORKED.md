# How the run worked: Q161x2_13_161-2_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_13_161-2_104

Page: cote 161-2, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 9 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 21 |
| low | 9 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:25:35 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=39
2026-12-02 08:26:03 UTC  CROP  P01 P01_c01.jpg scan_box=615,283,934,377 size=700x206
2026-12-02 08:26:03 UTC  CROP  P02 P02_c01.jpg scan_box=251,357,353,425 size=700x467
2026-12-02 08:26:04 UTC  CROP  P03 P03_c01.jpg scan_box=615,349,655,410 size=459x700
2026-12-02 08:26:04 UTC  CROP  P04 P04_c01.jpg scan_box=843,459,1099,541 size=700x224
2026-12-02 08:26:04 UTC  CROP  P05 P05_c01.jpg scan_box=568,549,679,617 size=700x429
2026-12-02 08:26:04 UTC  CROP  P06 P06_c01.jpg scan_box=915,588,1132,667 size=700x255
2026-12-02 08:26:04 UTC  CROP  P08 P08_c01.jpg scan_box=1161,688,1214,736 size=700x634
2026-12-02 08:26:04 UTC  CROP  P09 P09_c01.jpg scan_box=855,729,1161,816 size=700x199
2026-12-02 08:26:04 UTC  CROP  P09 P09_c02.jpg scan_box=241,742,376,810 size=700x353
2026-12-02 08:26:05 UTC  CROP  P10 P10_c01.jpg scan_box=554,945,681,1028 size=700x457
2026-12-02 08:26:05 UTC  CROP  P11 P11_c01.jpg scan_box=287,992,856,1051 size=700x73
2026-12-02 08:26:05 UTC  CROP  P13 P13_c01.jpg scan_box=834,1016,1009,1099 size=700x332
2026-12-02 08:26:05 UTC  CROP  P15 P15_c01.jpg scan_box=666,1087,1077,1197 size=700x187
2026-12-02 08:26:05 UTC  CROP  P17 P17_c01.jpg scan_box=1193,1178,1645,1263 size=700x132
2026-12-02 08:26:05 UTC  CROP  P18 P18_c01.jpg scan_box=523,1254,718,1322 size=700x244
2026-12-02 08:26:05 UTC  CROP  P20 P20_c01.jpg scan_box=208,1316,452,1381 size=700x186
2026-12-02 08:32:31 UTC  CROP  P21 P21_c01.jpg scan_box=901,1265,1480,1366 size=700x122
2026-12-02 08:32:31 UTC  CROP  P22 P22_c01.jpg scan_box=1312,1332,1450,1394 size=700x314
2026-12-02 08:32:31 UTC  CROP  P24 P24_c01.jpg scan_box=218,1377,488,1448 size=700x184
2026-12-02 08:32:31 UTC  CROP  P25 P25_c01.jpg scan_box=819,1374,1049,1427 size=700x161
2026-12-02 08:32:32 UTC  CROP  P26 P26_c01.jpg scan_box=203,1429,358,1488 size=700x266
2026-12-02 08:32:32 UTC  CROP  P27 P27_c01.jpg scan_box=483,1431,817,1484 size=700x111
2026-12-02 08:32:32 UTC  CROP  P30 P30_c01.jpg scan_box=1475,1458,1635,1537 size=700x346
2026-12-02 08:32:32 UTC  CROP  P31 P31_c01.jpg scan_box=279,1517,712,1598 size=700x131
2026-12-02 08:32:32 UTC  CROP  P32 P32_c01.jpg scan_box=536,1505,700,1563 size=700x248
2026-12-02 08:32:33 UTC  CROP  P33 P33_c01.jpg scan_box=395,1553,519,1609 size=700x316
2026-12-02 08:32:33 UTC  CROP  P34 P34_c01.jpg scan_box=1349,1628,1508,1709 size=700x357
2026-12-02 08:32:33 UTC  CROP  P35 P35_c01.jpg scan_box=694,1767,803,1846 size=700x507
2026-12-02 08:32:33 UTC  CROP  P36 P36_c01.jpg scan_box=411,1855,613,1931 size=700x263
2026-12-02 08:32:33 UTC  CROP  P37 P37_c01.jpg scan_box=235,1920,948,2013 size=700x91
2026-12-02 08:32:33 UTC  CROP  P38 P38_c01.jpg scan_box=1221,1909,1669,2007 size=700x153
2026-12-02 08:32:34 UTC  CROP  P39 P39_c01.jpg scan_box=598,2051,704,2121 size=700x462
2026-12-02 08:32:34 UTC  CROP  P40 P40_c01.jpg scan_box=16,1766,453,2221 size=672x700 on=G06
2026-12-02 08:33:18 UTC  CROP  P01 P01_c02.jpg scan_box=788,285,936,358 size=700x345
2026-12-02 08:33:19 UTC  CROP  P06 P06_c02.jpg scan_box=236,616,383,687 size=700x338
2026-12-02 08:33:19 UTC  CROP  P16 P16_c01.jpg scan_box=1007,1196,1141,1248 size=700x272
2026-12-02 08:33:19 UTC  CROP  P21 P21_c02.jpg scan_box=897,1295,1446,1357 size=700x79
2026-12-02 08:33:19 UTC  CROP  P31 P31_c02.jpg scan_box=341,1513,538,1571 size=700x206
2026-12-02 08:33:19 UTC  CROP  P40 P40_c02.jpg scan_box=16,2000,346,2214 size=700x454 on=G06
2026-12-02 08:33:19 UTC  CROP  P01 P01_c03.jpg scan_box=234,299,351,368 size=700x413
2026-12-02 08:33:20 UTC  CROP  P04 P04_c02.jpg scan_box=240,473,364,544 size=700x401
2026-12-02 08:34:25 UTC  READINGS  places=34 letters=68 seen_sha256=2b861236b99168020bd5bd35640c0180c1a6b4a4763e43a792260d2d230058c4
2026-12-02 08:37:15 UTC  APPLY  places=34 changed=14 page_sha256=0ae242b466908648b0d06a3f0737818a5061d286385fd7217e55126b9853c181 answers_sha256=ef2ebb4ee9cdca3fbf0ffc4d2efd9f9ef495801a3ec5a3bf87dbc209e7d6a50b unknown_commands=0
2026-12-02 08:37:15 UTC  DONE  all conditions hold
2026-12-02 09:03:49 UTC  APPLY  places=34 changed=14 page_sha256=0ae242b466908648b0d06a3f0737818a5061d286385fd7217e55126b9853c181 answers_sha256=b358059b8fd4ba2fe08d6c7ed9712229147fa9930d2b7f2b34f20c8d8fe6c673 unknown_commands=0
2026-12-02 09:03:49 UTC  DONE  all conditions hold
2026-12-02 09:04:25 UTC  DONE  all conditions hold
```
