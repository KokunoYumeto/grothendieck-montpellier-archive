# How the run worked: Q156x8_18_156-8_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_18_156-8_090

Page: cote 156-8, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:24:39 UTC  PLACES  places=23 pictures=11 his=0 placed_by_map=25
2026-12-03 12:26:08 UTC  CROP  P02 P02_c01.jpg scan_box=514,107,891,202 size=700x176
2026-12-03 12:26:08 UTC  CROP  P03 P03_c01.jpg scan_box=400,199,714,274 size=700x167
2026-12-03 12:26:08 UTC  CROP  P07 P07_c01.jpg scan_box=994,367,1182,558 size=689x700
2026-12-03 12:26:08 UTC  CROP  P08 P08_c01.jpg scan_box=1190,570,1411,646 size=700x241
2026-12-03 12:26:09 UTC  CROP  P09 P09_c01.jpg scan_box=310,641,623,717 size=700x170
2026-12-03 12:26:09 UTC  CROP  P10 P10_c01.jpg scan_box=327,723,514,765 size=700x157
2026-12-03 12:26:09 UTC  CROP  P11 P11_c01.jpg scan_box=515,758,801,853 size=700x233
2026-12-03 12:26:09 UTC  CROP  P12 P12_c01.jpg scan_box=418,905,954,1108 size=700x265
2026-12-03 12:26:09 UTC  CROP  P12 P12_c02.jpg scan_box=1138,952,1613,1108 size=700x230
2026-12-03 12:26:09 UTC  CROP  P13 P13_c01.jpg scan_box=308,1207,643,1274 size=700x140
2026-12-03 12:26:10 UTC  CROP  P14 P14_c01.jpg scan_box=470,1284,615,1341 size=700x275
2026-12-03 12:26:10 UTC  CROP  P15 P15_c01.jpg scan_box=317,1356,515,1416 size=700x212
2026-12-03 12:26:10 UTC  CROP  P16 P16_c01.jpg scan_box=1313,1351,1397,1436 size=692x700
2026-12-03 12:26:10 UTC  CROP  P17 P17_c01.jpg scan_box=843,1495,1172,1560 size=700x138
2026-12-03 12:26:10 UTC  CROP  P18 P18_c01.jpg scan_box=301,1599,1056,1658 size=700x55
2026-12-03 12:26:10 UTC  CROP  P19 P19_c01.jpg scan_box=668,1700,1112,1805 size=700x166
2026-12-03 12:26:11 UTC  CROP  P20 P20_c01.jpg scan_box=695,1815,1212,1992 size=700x240
2026-12-03 12:26:11 UTC  CROP  P20 P20_c02.jpg scan_box=1194,1871,1663,2060 size=700x282
2026-12-03 12:26:11 UTC  CROP  P21 P21_c01.jpg scan_box=656,2064,816,2133 size=700x302
2026-12-03 12:26:11 UTC  CROP  P24 P24_c01.jpg scan_box=951,2219,1042,2274 size=700x423
2026-12-03 12:26:11 UTC  CROP  P25 P25_c01.jpg scan_box=1055,2233,1093,2269 size=700x663
2026-12-03 12:26:11 UTC  CROP  P26 P26_c01.jpg scan_box=23,949,412,1533 size=466x700 on=page.jpg
2026-12-03 12:26:12 UTC  CROP  P27 P27_c01.jpg scan_box=15,1456,412,2068 size=454x700 on=page.jpg
2026-12-03 12:26:12 UTC  CROP  P28 P28_c01.jpg scan_box=27,1943,424,2319 size=700x663 on=page.jpg
2026-12-03 12:27:47 UTC  READINGS  places=23 letters=45 seen_sha256=16a0283d0ca22453cefa8b55b8b79349a4a71f86f709863d3af0718a207b3562
2026-12-03 12:29:27 UTC  CROP  P27 P27_c02.jpg scan_box=15,1864,412,2167 size=700x534 on=page.jpg
2026-12-03 12:29:28 UTC  CROP  P28 P28_c02.jpg scan_box=19,2039,420,2291 size=700x440 on=page.jpg
2026-12-03 12:29:28 UTC  CROP  P20 P20_c03.jpg scan_box=748,1919,1312,2041 size=700x151
2026-12-03 12:32:10 UTC  APPLY  places=23 changed=13 page_sha256=5575ee1631455c44597985ace205065220017249de379b655e5251ec0001fa29 answers_sha256=1b566f9c6380f56b4cd342f1de9b19bffdde55c0241e00c72a92e0a23c06c4a2 unknown_commands=1
2026-12-03 12:32:10 UTC  DONE  all conditions hold
2026-12-03 12:32:32 UTC  APPLY  places=23 changed=13 page_sha256=3d4466a0662a2c4e8b1a709b969451982d03084c44fe31fd49c739f14338e696 answers_sha256=9c9c58b15d30dff37eba8f2d270eeda54ea14fc50b1ea8a5023572bbd0b72263 unknown_commands=0
2026-12-03 12:32:32 UTC  DONE  all conditions hold
```
