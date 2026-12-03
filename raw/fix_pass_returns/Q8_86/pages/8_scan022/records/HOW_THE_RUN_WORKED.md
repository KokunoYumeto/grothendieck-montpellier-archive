# How the run worked: Q8_86_8_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_86_8_022

Page: cote 8, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:42:36 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=20
2026-12-03 08:43:38 UTC  CROP  P01 P01_c01.jpg scan_box=226,73,288,154 size=536x700 on=page.jpg
2026-12-03 08:43:38 UTC  CROP  P02 P02_c01.jpg scan_box=379,69,493,160 size=700x559
2026-12-03 08:43:38 UTC  CROP  P03 P03_c01.jpg scan_box=1007,189,1123,275 size=700x519
2026-12-03 08:43:38 UTC  CROP  P04 P04_c01.jpg scan_box=804,310,1109,387 size=700x177
2026-12-03 08:43:39 UTC  CROP  P05 P05_c01.jpg scan_box=552,470,719,570 size=700x419
2026-12-03 08:43:39 UTC  CROP  P05 P05_c02.jpg scan_box=791,450,1022,618 size=700x509
2026-12-03 08:43:39 UTC  CROP  P06 P06_c01.jpg scan_box=1173,398,1674,533 size=700x189
2026-12-03 08:43:39 UTC  CROP  P07 P07_c01.jpg scan_box=587,652,1060,774 size=700x181
2026-12-03 08:43:39 UTC  CROP  P07 P07_c02.jpg scan_box=818,789,1202,872 size=700x151 on=G02
2026-12-03 08:43:39 UTC  CROP  P09 P09_c01.jpg scan_box=848,952,1029,1023 size=700x275
2026-12-03 08:43:39 UTC  CROP  P10 P10_c01.jpg scan_box=732,1037,892,1119 size=700x359
2026-12-03 08:43:40 UTC  CROP  P10 P10_c02.jpg scan_box=1074,1008,1239,1101 size=700x395
2026-12-03 08:43:40 UTC  CROP  P10 P10_c03.jpg scan_box=734,1175,1292,1277 size=700x128
2026-12-03 08:43:40 UTC  CROP  P11 P11_c01.jpg scan_box=213,1252,386,1339 size=700x352
2026-12-03 08:43:40 UTC  CROP  P11 P11_c02.jpg scan_box=378,1246,605,1330 size=700x259
2026-12-03 08:43:40 UTC  CROP  P12 P12_c01.jpg scan_box=202,1347,657,1429 size=700x126
2026-12-03 08:43:40 UTC  CROP  P12 P12_c02.jpg scan_box=655,1343,1078,1422 size=700x131
2026-12-03 08:43:41 UTC  CROP  P13 P13_c01.jpg scan_box=297,1350,711,1504 size=700x260
2026-12-03 08:43:41 UTC  CROP  P14 P14_c01.jpg scan_box=202,1455,727,1569 size=700x152
2026-12-03 08:43:41 UTC  CROP  P14 P14_c02.jpg scan_box=738,1408,1345,1511 size=700x119
2026-12-03 08:43:41 UTC  CROP  P15 P15_c01.jpg scan_box=442,1510,828,1584 size=700x134
2026-12-03 08:43:41 UTC  CROP  P16 P16_c01.jpg scan_box=439,1595,949,1714 size=700x163
2026-12-03 08:43:41 UTC  CROP  P17 P17_c01.jpg scan_box=1078,1602,1507,1688 size=700x140
2026-12-03 08:43:42 UTC  CROP  P18 P18_c01.jpg scan_box=465,1693,968,1808 size=700x160
2026-12-03 08:43:42 UTC  CROP  P19 P19_c01.jpg scan_box=812,1789,1152,1862 size=700x150
2026-12-03 08:43:42 UTC  CROP  P20 P20_c01.jpg scan_box=637,1890,909,2038 size=700x381
2026-12-03 08:43:42 UTC  CROP  P20 P20_c02.jpg scan_box=962,1919,1320,2002 size=700x162
2026-12-03 08:43:42 UTC  CROP  P21 P21_c01.jpg scan_box=1191,526,1674,661 size=700x196 on=G01
2026-12-03 08:44:23 UTC  CROP  P11 P11_c03.jpg scan_box=1072,1171,1300,1245 size=700x227 on=G02
2026-12-03 08:44:24 UTC  CROP  P12 P12_c03.jpg scan_box=115,1207,684,1350 size=700x176 on=page.jpg
2026-12-03 08:44:24 UTC  CROP  P13 P13_c02.jpg scan_box=759,1324,897,1397 size=700x370 on=G03
2026-12-03 08:44:24 UTC  CROP  P14 P14_c03.jpg scan_box=267,1487,529,1556 size=700x184
2026-12-03 08:44:24 UTC  CROP  P14 P14_c04.jpg scan_box=578,1476,732,1523 size=700x214
2026-12-03 08:44:24 UTC  CROP  P10 P10_c04.jpg scan_box=801,1206,936,1278 size=700x373
2026-12-03 08:45:11 UTC  READINGS  places=20 letters=38 seen_sha256=e3a3a01156f5faa5f059d686bcf10b6aa739094673b4dbaaa5f12f24fdcc077d
2026-12-03 08:45:45 UTC  CROP  P14 P14_c05.jpg scan_box=658,1471,722,1517 size=700x503
2026-12-03 08:48:03 UTC  APPLY  places=20 changed=13 page_sha256=d6995f78ca55c1882c48f3d9ed7f0769ebc0537d89aa53beb71901dde585a49a answers_sha256=c874213947eb9d3f2746b8525fb8b058927bc1d09533ed65b950cfb2e4b814fa unknown_commands=0
2026-12-03 08:48:03 UTC  DONE  all conditions hold
```
