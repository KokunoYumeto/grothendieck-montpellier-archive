# How the run worked: FIXA30_79_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_009

Page: cote 79, scan 9. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:17:16 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=16
2026-12-01 15:17:40 UTC  CROP  P01 P01_c01.jpg scan_box=796,174,1066,256 size=700x213
2026-12-01 15:17:40 UTC  CROP  P01 P01_c02.jpg scan_box=1096,147,1271,266 size=700x476
2026-12-01 15:17:40 UTC  CROP  P02 P02_c01.jpg scan_box=1252,363,1474,446 size=700x262
2026-12-01 15:17:40 UTC  CROP  P03 P03_c01.jpg scan_box=324,495,589,583 size=700x232
2026-12-01 15:17:40 UTC  CROP  P04 P04_c01.jpg scan_box=1081,480,1304,561 size=700x254
2026-12-01 15:17:40 UTC  CROP  P05 P05_c01.jpg scan_box=1327,671,1443,776 size=700x634
2026-12-01 15:17:40 UTC  CROP  P06 P06_c01.jpg scan_box=708,800,1060,904 size=700x207
2026-12-01 15:17:40 UTC  CROP  P07 P07_c01.jpg scan_box=300,965,661,1074 size=700x211
2026-12-01 15:17:40 UTC  CROP  P08 P08_c01.jpg scan_box=664,1066,789,1159 size=700x521
2026-12-01 15:17:40 UTC  CROP  P08 P08_c02.jpg scan_box=828,1063,1094,1222 size=700x418
2026-12-01 15:17:40 UTC  CROP  P09 P09_c01.jpg scan_box=918,1252,1102,1347 size=700x361
2026-12-01 15:17:40 UTC  CROP  P10 P10_c01.jpg scan_box=960,1327,1123,1401 size=700x318
2026-12-01 15:17:40 UTC  CROP  P11 P11_c01.jpg scan_box=492,1511,719,1663 size=700x469
2026-12-01 15:17:40 UTC  CROP  P12 P12_c01.jpg scan_box=532,1652,684,1763 size=700x511
2026-12-01 15:17:40 UTC  CROP  P12 P12_c02.jpg scan_box=824,1610,1145,1719 size=700x238
2026-12-01 15:17:40 UTC  CROP  P12 P12_c03.jpg scan_box=1226,1594,1612,1721 size=700x230
2026-12-01 15:17:40 UTC  CROP  P12 P12_c04.jpg scan_box=801,1730,1093,1851 size=700x290
2026-12-01 15:17:40 UTC  CROP  P12 P12_c05.jpg scan_box=1223,1719,1639,1888 size=700x284
2026-12-01 15:17:40 UTC  CROP  P13 P13_c01.jpg scan_box=367,1792,520,1921 size=700x590
2026-12-01 15:17:40 UTC  CROP  P14 P14_c01.jpg scan_box=777,1937,1180,2113 size=700x306 on=page.jpg
2026-12-01 15:17:41 UTC  CROP  P16 P16_c01.jpg scan_box=1346,2035,1542,2124 size=700x318
2026-12-01 15:17:41 UTC  CROP  P17 P17_c01.jpg scan_box=330,2263,478,2343 size=700x378
2026-12-01 15:17:41 UTC  CROP  P18 P18_c01.jpg scan_box=19,681,423,1132 size=627x700 on=page.jpg
2026-12-01 15:17:41 UTC  CROP  P18 P18_c02.jpg scan_box=15,1088,407,1559 size=583x700 on=page.jpg
2026-12-01 15:17:41 UTC  CROP  P18 P18_c03.jpg scan_box=7,1423,315,1782 size=601x700 on=page.jpg
2026-12-01 15:17:41 UTC  CROP  P19 P19_c01.jpg scan_box=15,1901,790,2185 size=700x257 on=page.jpg
2026-12-01 15:17:41 UTC  CROP  P19 P19_c02.jpg scan_box=15,2076,538,2332 size=700x343 on=page.jpg
2026-12-01 15:17:41 UTC  CROP  P20 P20_c01.jpg scan_box=19,2076,594,2332 size=700x312 on=page.jpg
2026-12-01 15:21:03 UTC  CROP  P19 P19_c03.jpg scan_box=11,1108,355,1475 size=656x700 on=page
2026-12-01 15:21:04 UTC  CROP  P19 P19_c04.jpg scan_box=11,1339,347,1802 size=508x700 on=page
2026-12-01 15:21:04 UTC  CROP  P13 P13_c02.jpg scan_box=273,1806,398,1926 size=700x672 on=G04
2026-12-01 15:21:37 UTC  READINGS  places=19 letters=26 seen_sha256=0ff344b3c9e95225c8a3aa661e4db6570f02ec84dd1369a77fea926a639e93e5
2026-12-01 15:21:56 UTC  CROP  P04 P04_c02.jpg scan_box=1081,482,1228,555 size=700x348 on=G02
2026-12-01 15:21:56 UTC  CROP  P20 P20_c02.jpg scan_box=368,1955,789,2127 size=700x286 on=M03
2026-12-01 15:21:56 UTC  CROP  P19 P19_c05.jpg scan_box=103,1032,370,1306 size=682x700 on=M01
2026-12-01 15:23:30 UTC  APPLY  places=19 changed=10 page_sha256=da488f02b491b4e7cc7287414e8e217a2b7c94d2659c5532f9e495ae33265332 answers_sha256=0c363d03775c71fd2530792f04beadca09e54d1e1078217f9e81eed13115a896 unknown_commands=0
2026-12-01 15:24:02 UTC  DONE  all conditions hold
2026-12-01 15:39:47 UTC  DONE  all conditions hold
```
