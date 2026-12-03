# How the run worked: Q93_23_93_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_23_93_062

Page: cote 93, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 41 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

41 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 12 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 33 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:18 UTC  PLACES  places=41 pictures=7 his=0 placed_by_map=51
2026-12-03 08:38:00 UTC  CROP  P01 P01_c01.jpg scan_box=692,28,804,138 size=700x688
2026-12-03 08:38:00 UTC  CROP  P02 P02_c01.jpg scan_box=837,36,973,129 size=700x479
2026-12-03 08:38:00 UTC  CROP  P03 P03_c01.jpg scan_box=1050,75,1314,142 size=700x178
2026-12-03 08:38:00 UTC  CROP  P05 P05_c01.jpg scan_box=765,140,830,199 size=700x635
2026-12-03 08:38:00 UTC  CROP  P06 P06_c01.jpg scan_box=822,115,1155,182 size=700x141
2026-12-03 08:38:00 UTC  CROP  P07 P07_c01.jpg scan_box=201,203,552,278 size=700x150
2026-12-03 08:38:01 UTC  CROP  P08 P08_c01.jpg scan_box=624,201,758,265 size=700x334
2026-12-03 08:38:01 UTC  CROP  P10 P10_c01.jpg scan_box=1234,201,1407,282 size=700x328
2026-12-03 08:38:01 UTC  CROP  P12 P12_c01.jpg scan_box=527,472,589,540 size=638x700
2026-12-03 08:38:01 UTC  CROP  P14 P14_c01.jpg scan_box=216,564,390,651 size=700x350
2026-12-03 08:38:01 UTC  CROP  P15 P15_c01.jpg scan_box=591,513,701,634 size=636x700
2026-12-03 08:38:01 UTC  CROP  P16 P16_c01.jpg scan_box=542,599,832,719 size=700x290
2026-12-03 08:38:02 UTC  CROP  P16 P16_c02.jpg scan_box=834,613,1115,739 size=700x314
2026-12-03 08:38:02 UTC  CROP  P16 P16_c03.jpg scan_box=1012,694,1415,787 size=700x162
2026-12-03 08:38:02 UTC  CROP  P17 P17_c01.jpg scan_box=664,775,744,856 size=691x700 on=G03
2026-12-03 08:38:02 UTC  CROP  P18 P18_c01.jpg scan_box=1330,895,1491,1001 size=700x461
2026-12-03 08:38:02 UTC  CROP  P19 P19_c01.jpg scan_box=1493,916,1580,983 size=700x539
2026-12-03 08:38:02 UTC  CROP  P20 P20_c01.jpg scan_box=251,990,383,1061 size=700x377
2026-12-03 08:38:02 UTC  CROP  P22 P22_c01.jpg scan_box=919,978,1039,1039 size=700x356
2026-12-03 08:38:03 UTC  CROP  P23 P23_c01.jpg scan_box=208,1147,666,1214 size=700x102
2026-12-03 08:38:03 UTC  CROP  P26 P26_c01.jpg scan_box=746,1192,860,1269 size=700x473 on=G04
2026-12-03 08:38:03 UTC  CROP  P27 P27_c01.jpg scan_box=1002,1184,1070,1263 size=603x700 on=G04
2026-12-03 08:39:34 UTC  CROP  P28 P28_c01.jpg scan_box=625,1280,732,1372 size=700x602
2026-12-03 08:39:34 UTC  CROP  P29 P29_c01.jpg scan_box=752,1298,925,1374 size=700x308
2026-12-03 08:39:34 UTC  CROP  P30 P30_c01.jpg scan_box=1319,1281,1383,1345 size=700x700
2026-12-03 08:39:34 UTC  CROP  P31 P31_c01.jpg scan_box=786,1333,1024,1421 size=700x259
2026-12-03 08:39:34 UTC  CROP  P33 P33_c01.jpg scan_box=1427,1431,1611,1501 size=700x266
2026-12-03 08:39:35 UTC  CROP  P35 P35_c01.jpg scan_box=278,1659,592,1749 size=700x201
2026-12-03 08:39:35 UTC  CROP  P36 P36_c01.jpg scan_box=292,1763,632,1829 size=700x136
2026-12-03 08:39:35 UTC  CROP  P36 P36_c02.jpg scan_box=1098,1704,1273,1812 size=700x432
2026-12-03 08:39:35 UTC  CROP  P36 P36_c03.jpg scan_box=1482,1735,1583,1830 size=700x658
2026-12-03 08:39:35 UTC  CROP  P38 P38_c01.jpg scan_box=985,1812,1260,1893 size=700x206
2026-12-03 08:39:35 UTC  CROP  P39 P39_c01.jpg scan_box=441,1884,836,1995 size=700x197
2026-12-03 08:39:36 UTC  CROP  P42 P42_c01.jpg scan_box=598,2052,737,2127 size=700x378
2026-12-03 08:39:36 UTC  CROP  P43 P43_c01.jpg scan_box=898,2048,1081,2124 size=700x291
2026-12-03 08:39:36 UTC  CROP  P44 P44_c01.jpg scan_box=1135,2047,1450,2111 size=700x142
2026-12-03 08:39:36 UTC  CROP  P45 P45_c01.jpg scan_box=505,2098,651,2167 size=700x331
2026-12-03 08:39:36 UTC  CROP  P46 P46_c01.jpg scan_box=799,2096,961,2174 size=700x337
2026-12-03 08:39:36 UTC  CROP  P47 P47_c01.jpg scan_box=1192,2102,1386,2189 size=700x314
2026-12-03 08:39:36 UTC  CROP  P48 P48_c01.jpg scan_box=270,2166,568,2243 size=700x181
2026-12-03 08:39:37 UTC  CROP  P52 P52_c01.jpg scan_box=692,21,809,93 size=700x431 on=G01
2026-12-03 08:39:37 UTC  CROP  P53 P53_c01.jpg scan_box=24,1423,539,1579 size=700x212 on=G05
2026-12-03 08:39:37 UTC  CROP  P53 P53_c02.jpg scan_box=173,1558,793,1677 size=700x134 on=G05
2026-12-03 08:39:37 UTC  CROP  P53 P53_c03.jpg scan_box=20,1657,302,1892 size=700x583 on=G06
2026-12-03 08:40:37 UTC  CROP  P11 P11_c01.jpg scan_box=932,385,1038,448 size=700x416
2026-12-03 08:40:37 UTC  CROP  P16 P16_c04.jpg scan_box=1024,609,1101,705 size=561x700
2026-12-03 08:41:50 UTC  READINGS  places=41 letters=79 seen_sha256=b2db93477c5372c578be4defe5eba00d60659072ff13868ea94ea391b8561793
2026-12-03 08:47:05 UTC  APPLY  places=41 changed=23 page_sha256=78255cde92aa3b6af89936b60e2f8e94a0d139fd5d9cec7df309646783fe854d answers_sha256=7b66fd08998c1cbad5fba7762838f2eb7cd255613ebc63a2538a89b8d98c792d unknown_commands=0
2026-12-03 08:47:05 UTC  DONE  all conditions hold
```
