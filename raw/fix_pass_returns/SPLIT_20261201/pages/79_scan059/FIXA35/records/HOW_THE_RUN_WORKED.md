# How the run worked: FIXA35_79_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_059

Page: cote 79, scan 59. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:19:12 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=18
2026-12-01 15:19:34 UTC  CROP  P01 P01_c01.jpg scan_box=1055,22,1298,124 size=700x294
2026-12-01 15:19:34 UTC  CROP  P02 P02_c01.jpg scan_box=1544,82,1626,164 size=700x700
2026-12-01 15:19:34 UTC  CROP  P03 P03_c01.jpg scan_box=1177,167,1511,275 size=700x226
2026-12-01 15:19:34 UTC  CROP  P04 P04_c01.jpg scan_box=590,274,1026,419 size=700x233
2026-12-01 15:19:34 UTC  CROP  P05 P05_c01.jpg scan_box=512,671,668,808 size=700x615
2026-12-01 15:19:34 UTC  CROP  P06 P06_c01.jpg scan_box=459,911,1263,1074 size=700x142
2026-12-01 15:19:34 UTC  CROP  P08 P08_c01.jpg scan_box=790,998,1003,1106 size=700x355
2026-12-01 15:19:34 UTC  CROP  P10 P10_c01.jpg scan_box=1088,1107,1346,1215 size=700x293
2026-12-01 15:19:34 UTC  CROP  P11 P11_c01.jpg scan_box=517,1136,1046,1237 size=700x134
2026-12-01 15:19:34 UTC  CROP  P12 P12_c01.jpg scan_box=960,1198,1306,1320 size=700x247
2026-12-01 15:19:34 UTC  CROP  P13 P13_c01.jpg scan_box=298,1539,403,1627 size=700x587
2026-12-01 15:19:34 UTC  CROP  P14 P14_c01.jpg scan_box=473,1520,586,1608 size=700x545
2026-12-01 15:19:34 UTC  CROP  P15 P15_c01.jpg scan_box=604,1529,703,1593 size=700x453
2026-12-01 15:19:34 UTC  CROP  P16 P16_c01.jpg scan_box=940,1462,1434,1573 size=700x157
2026-12-01 15:19:34 UTC  CROP  P17 P17_c01.jpg scan_box=1163,1567,1414,1647 size=700x223
2026-12-01 15:19:34 UTC  CROP  P18 P18_c01.jpg scan_box=445,1844,626,1969 size=700x483
2026-12-01 15:19:34 UTC  CROP  P18 P18_c02.jpg scan_box=970,1775,1243,1905 size=700x333
2026-12-01 15:19:34 UTC  CROP  P18 P18_c03.jpg scan_box=1252,1713,1661,1946 size=700x399
2026-12-01 15:19:34 UTC  CROP  P18 P18_c04.jpg scan_box=1223,1944,1658,2087 size=700x230
2026-12-01 15:19:34 UTC  CROP  P19 P19_c01.jpg scan_box=843,2076,1057,2160 size=700x275
2026-12-01 15:19:34 UTC  CROP  P20 P20_c01.jpg scan_box=478,2185,895,2328 size=700x240
2026-12-01 15:19:34 UTC  CROP  P20 P20_c02.jpg scan_box=875,2136,1258,2290 size=700x281
2026-12-01 15:19:34 UTC  CROP  P21 P21_c01.jpg scan_box=3,934,476,1418 size=684x700 on=page.jpg
2026-12-01 15:19:57 UTC  CROP  P18 P18_c05.jpg scan_box=639,1806,980,1946 size=700x287
2026-12-01 15:19:57 UTC  CROP  P18 P18_c06.jpg scan_box=1447,1943,1559,2010 size=700x419
2026-12-01 15:19:58 UTC  CROP  P06 P06_c02.jpg scan_box=43,914,428,1143 size=700x416 on=page.jpg
2026-12-01 15:19:58 UTC  CROP  P14 P14_c02.jpg scan_box=473,1537,582,1616 size=700x507
2026-12-01 15:19:58 UTC  CROP  P21 P21_c02.jpg scan_box=35,918,484,1414 size=634x700 on=page.jpg
2026-12-01 15:20:28 UTC  READINGS  places=19 letters=29 seen_sha256=c63c6760bfe62d63d64116035e2855e03671a9c2b60f784d7860d794966ebfdf
2026-12-01 15:20:42 UTC  CROP  P18 P18_c07.jpg scan_box=1397,1940,1576,2087 size=700x575
2026-12-01 15:20:42 UTC  CROP  P15 P15_c02.jpg scan_box=605,1526,705,1605 size=700x553
2026-12-01 15:20:43 UTC  CROP  P01 P01_c02.jpg scan_box=1115,25,1224,83 size=700x372
2026-12-01 15:20:43 UTC  CROP  P10 P10_c02.jpg scan_box=123,1038,524,1362 size=700x566 on=page.jpg
2026-12-01 15:21:46 UTC  APPLY  places=19 changed=8 page_sha256=94e6440c67af459fd2980cb1247a730ca3e9a9ea3a6ebb7fbcc0f553855cf4f7 answers_sha256=7650d1e76b69650b5f8bacaa56fea23fc635b3d4500d5a83c3fc6f2903b92f50 unknown_commands=0
2026-12-01 15:21:47 UTC  DONE  all conditions hold
2026-12-01 15:37:01 UTC  DONE  all conditions hold
```
