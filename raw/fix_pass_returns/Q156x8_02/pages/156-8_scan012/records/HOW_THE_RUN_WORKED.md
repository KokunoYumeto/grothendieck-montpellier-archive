# How the run worked: Q156x8_02_156-8_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_02_156-8_012

Page: cote 156-8, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 09:03:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 26 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:55:52 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=36
2026-12-03 08:57:01 UTC  CROP  P01 P01_c01.jpg scan_box=642,84,777,170 size=700x446
2026-12-03 08:57:01 UTC  CROP  P01 P01_c02.jpg scan_box=791,66,1095,188 size=700x281
2026-12-03 08:57:01 UTC  CROP  P03 P03_c01.jpg scan_box=698,168,787,244 size=700x598
2026-12-03 08:57:02 UTC  CROP  P04 P04_c01.jpg scan_box=984,225,1069,312 size=684x700
2026-12-03 08:57:02 UTC  CROP  P05 P05_c01.jpg scan_box=749,338,989,421 size=700x242
2026-12-03 08:57:02 UTC  CROP  P06 P06_c01.jpg scan_box=313,438,490,488 size=700x198
2026-12-03 08:57:02 UTC  CROP  P07 P07_c01.jpg scan_box=277,471,445,524 size=700x221
2026-12-03 08:57:02 UTC  CROP  P08 P08_c01.jpg scan_box=822,494,1076,585 size=700x251
2026-12-03 08:57:02 UTC  CROP  P09 P09_c01.jpg scan_box=1196,471,1272,555 size=633x700
2026-12-03 08:57:03 UTC  CROP  P10 P10_c01.jpg scan_box=1372,478,1658,554 size=700x186
2026-12-03 08:57:03 UTC  CROP  P11 P11_c01.jpg scan_box=730,677,909,749 size=700x282
2026-12-03 08:57:03 UTC  CROP  P13 P13_c01.jpg scan_box=1412,647,1606,719 size=700x260
2026-12-03 08:57:03 UTC  CROP  P15 P15_c01.jpg scan_box=307,850,541,956 size=700x317
2026-12-03 08:57:03 UTC  CROP  P18 P18_c01.jpg scan_box=811,908,1060,995 size=700x245
2026-12-03 08:57:03 UTC  CROP  P21 P21_c01.jpg scan_box=1314,973,1477,1053 size=700x344
2026-12-03 08:57:03 UTC  CROP  P22 P22_c01.jpg scan_box=307,1098,777,1187 size=700x133
2026-12-03 08:57:04 UTC  CROP  P23 P23_c01.jpg scan_box=664,1173,1508,1272 size=700x82
2026-12-03 08:57:04 UTC  CROP  P24 P24_c01.jpg scan_box=663,1349,944,1505 size=700x389
2026-12-03 08:57:51 UTC  CROP  P10 P10_c02.jpg scan_box=272,585,542,672 size=700x226
2026-12-03 08:57:52 UTC  CROP  P26 P26_c01.jpg scan_box=822,1519,956,1582 size=700x329
2026-12-03 08:57:52 UTC  CROP  P27 P27_c01.jpg scan_box=649,1581,975,1658 size=700x165
2026-12-03 08:57:52 UTC  CROP  P28 P28_c01.jpg scan_box=702,1651,938,1821 size=700x504
2026-12-03 08:57:52 UTC  CROP  P32 P32_c01.jpg scan_box=730,1951,895,2021 size=700x297
2026-12-03 08:57:52 UTC  CROP  P33 P33_c01.jpg scan_box=830,1976,936,2069 size=700x614
2026-12-03 08:57:52 UTC  CROP  P34 P34_c01.jpg scan_box=930,1950,1105,2021 size=700x284
2026-12-03 08:57:53 UTC  CROP  P35 P35_c01.jpg scan_box=504,2074,772,2150 size=700x199
2026-12-03 08:57:53 UTC  CROP  P35 P35_c02.jpg scan_box=983,2050,1253,2135 size=700x220
2026-12-03 08:57:53 UTC  CROP  P36 P36_c01.jpg scan_box=309,2123,667,2221 size=700x192
2026-12-03 08:57:53 UTC  CROP  P37 P37_c01.jpg scan_box=15,477,538,912 size=700x582 on=page.jpg
2026-12-03 08:57:53 UTC  CROP  P38 P38_c01.jpg scan_box=1,1008,205,1302 size=486x700
2026-12-03 08:57:53 UTC  CROP  P39 P39_c01.jpg scan_box=561,557,973,753 size=700x333 on=page.jpg
2026-12-03 08:58:56 UTC  READINGS  places=30 letters=55 seen_sha256=6eda35c54bcf294c6c30f6adf6c3205b4afa1f38faf12c06f07017a33bbd6602
2026-12-03 09:00:24 UTC  CROP  P38 P38_c02.jpg scan_box=569,509,1112,761 size=700x325 on=page.jpg
2026-12-03 09:00:24 UTC  CROP  P39 P39_c02.jpg scan_box=7,963,307,1362 size=526x700 on=page.jpg
2026-12-03 09:00:25 UTC  CROP  P13 P13_c02.jpg scan_box=1419,655,1490,719 size=700x631
2026-12-03 09:00:25 UTC  CROP  P27 P27_c02.jpg scan_box=807,1584,985,1653 size=700x271
2026-12-03 09:01:09 UTC  CROP  P38 P38_c03.jpg scan_box=663,615,848,708 size=700x352 on=G02
2026-12-03 09:03:07 UTC  APPLY  places=30 changed=12 page_sha256=25d50d864d4bba4ec5087c252174090c7e3e4078a70ebaab4ba3523d54922414 answers_sha256=9ee04090ca2e7a93bbfd78a60ca01004d9612820d3ded0881d63e8190ca28d81 unknown_commands=0
2026-12-03 09:03:07 UTC  DONE  all conditions hold
```
