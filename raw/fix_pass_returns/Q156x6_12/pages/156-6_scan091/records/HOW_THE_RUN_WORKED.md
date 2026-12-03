# How the run worked: Q156x6_12_156-6_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_12_156-6_091

Page: cote 156-6, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 09:29:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 17 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 14 |
| open | 11 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 9 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 12 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:21:33 UTC  PLACES  places=33 pictures=6 his=17 placed_by_map=42
2026-12-03 09:22:39 UTC  CROP  P03 P03_c01.jpg scan_box=1469,237,1585,338 size=700x609
2026-12-03 09:22:40 UTC  CROP  P04 P04_c01.jpg scan_box=458,391,524,460 size=670x700
2026-12-03 09:22:40 UTC  CROP  P05 P05_c01.jpg scan_box=745,360,829,438 size=700x650
2026-12-03 09:22:40 UTC  CROP  P06 P06_c01.jpg scan_box=553,583,750,661 size=700x277
2026-12-03 09:22:40 UTC  CROP  P07 P07_c01.jpg scan_box=274,785,539,894 size=700x288
2026-12-03 09:22:40 UTC  CROP  P08 P08_c01.jpg scan_box=605,875,751,976 size=700x484
2026-12-03 09:22:40 UTC  CROP  P11 P11_c01.jpg scan_box=899,965,1026,1035 size=700x386
2026-12-03 09:22:41 UTC  CROP  P12 P12_c01.jpg scan_box=1177,979,1380,1063 size=700x290
2026-12-03 09:22:41 UTC  CROP  P13 P13_c01.jpg scan_box=1050,1145,1440,1244 size=700x178
2026-12-03 09:22:41 UTC  CROP  P14 P14_c01.jpg scan_box=661,1265,841,1338 size=700x284
2026-12-03 09:22:41 UTC  CROP  P15 P15_c01.jpg scan_box=1332,1243,1466,1338 size=700x496
2026-12-03 09:22:41 UTC  CROP  P16 P16_c01.jpg scan_box=253,1357,665,1426 size=700x117
2026-12-03 09:22:41 UTC  CROP  P17 P17_c01.jpg scan_box=678,1306,1117,1406 size=700x159
2026-12-03 09:22:41 UTC  CROP  P18 P18_c01.jpg scan_box=1176,1350,1666,1466 size=700x166
2026-12-03 09:22:42 UTC  CROP  P19 P19_c01.jpg scan_box=476,1462,555,1569 size=517x700
2026-12-03 09:22:42 UTC  CROP  P20 P20_c01.jpg scan_box=856,1452,967,1540 size=700x555
2026-12-03 09:22:42 UTC  CROP  P21 P21_c01.jpg scan_box=973,1438,1058,1540 size=583x700
2026-12-03 09:23:31 UTC  CROP  P25 P25_c01.jpg scan_box=1078,1525,1361,1612 size=700x215
2026-12-03 09:23:32 UTC  CROP  P26 P26_c01.jpg scan_box=276,1672,479,1786 size=700x393
2026-12-03 09:23:32 UTC  CROP  P27 P27_c01.jpg scan_box=1087,1641,1380,1761 size=700x287
2026-12-03 09:23:32 UTC  CROP  P28 P28_c01.jpg scan_box=378,1775,613,1854 size=700x235
2026-12-03 09:23:32 UTC  CROP  P30 P30_c01.jpg scan_box=1139,1757,1435,1844 size=700x206
2026-12-03 09:23:32 UTC  CROP  P31 P31_c01.jpg scan_box=1433,1762,1528,1846 size=700x619
2026-12-03 09:23:32 UTC  CROP  P32 P32_c01.jpg scan_box=1516,1745,1663,1833 size=700x419
2026-12-03 09:23:32 UTC  CROP  P33 P33_c01.jpg scan_box=256,1887,412,1969 size=700x368
2026-12-03 09:23:33 UTC  CROP  P37 P37_c01.jpg scan_box=352,1916,566,2007 size=700x298
2026-12-03 09:23:33 UTC  CROP  P38 P38_c01.jpg scan_box=769,1909,931,1991 size=700x354
2026-12-03 09:23:33 UTC  CROP  P39 P39_c01.jpg scan_box=266,2083,346,2156 size=700x639
2026-12-03 09:23:33 UTC  CROP  P40 P40_c01.jpg scan_box=1056,2050,1134,2129 size=691x700
2026-12-03 09:23:33 UTC  CROP  P41 P41_c01.jpg scan_box=580,2160,712,2246 size=700x456
2026-12-03 09:23:33 UTC  CROP  P42 P42_c01.jpg scan_box=1211,2152,1326,2237 size=700x517
2026-12-03 09:23:33 UTC  CROP  P43 P43_c01.jpg scan_box=11,839,304,1183 size=596x700 on=page.jpg
2026-12-03 09:23:33 UTC  CROP  X01 X01_c01.jpg scan_box=581,1369,665,1426 size=700x475 on=G03
2026-12-03 09:25:33 UTC  READINGS  places=33 letters=60 seen_sha256=88aaee231d8fc115f503a0b457a82d7341aae5c3e108a13507ccc68b16603cd0
2026-12-03 09:27:02 UTC  CROP  P18 P18_c02.jpg scan_box=777,1389,1223,1473 size=700x132
2026-12-03 09:29:10 UTC  APPLY  places=33 changed=21 page_sha256=51307ca96d7ef7599243cc3ca672f2e0c31bdeca9ebf4788f3ec37e504f8c605 answers_sha256=8669ea82a234be914d9d0c8345ac72ae16c14562b06b2ac254e3d3033f3f8f66 unknown_commands=0
2026-12-03 09:29:10 UTC  DONE  all conditions hold
```
