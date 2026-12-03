# How the run worked: Q69_07_69_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_07_69_078

Page: cote 69, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 08:34:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 7 |
| PLAIN | 5 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 23 |
| low | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:20:57 UTC  PLACES  places=31 pictures=4 his=0 placed_by_map=17
2026-12-03 08:23:06 UTC  CROP  P02 P02_c01.jpg scan_box=914,31,994,71 size=700x350
2026-12-03 08:23:06 UTC  CROP  P04 P04_c01.jpg scan_box=910,86,994,129 size=700x358
2026-12-03 08:23:06 UTC  CROP  P05 P05_c01.jpg scan_box=759,159,898,213 size=700x272
2026-12-03 08:23:06 UTC  CROP  P06 P06_c01.jpg scan_box=919,165,1223,247 size=700x189
2026-12-03 08:23:06 UTC  CROP  P07 P07_c01.jpg scan_box=601,230,850,282 size=700x146
2026-12-03 08:23:06 UTC  CROP  P08 P08_c01.jpg scan_box=1253,289,1440,349 size=700x225
2026-12-03 08:23:06 UTC  CROP  P08 P08_c02.jpg scan_box=1479,281,1607,328 size=700x257
2026-12-03 08:23:06 UTC  CROP  P10 P10_c01.jpg scan_box=769,392,1112,462 size=700x143
2026-12-03 08:23:07 UTC  CROP  P12 P12_c01.jpg scan_box=989,469,1102,525 size=700x347
2026-12-03 08:23:07 UTC  CROP  P13 P13_c01.jpg scan_box=775,572,915,617 size=700x225
2026-12-03 08:23:07 UTC  CROP  P13 P13_c02.jpg scan_box=848,633,960,680 size=700x294
2026-12-03 08:23:07 UTC  CROP  P13 P13_c03.jpg scan_box=718,720,871,779 size=700x270
2026-12-03 08:23:07 UTC  CROP  P14 P14_c01.jpg scan_box=796,886,848,942 size=650x700
2026-12-03 08:23:07 UTC  CROP  P15 P15_c01.jpg scan_box=826,981,897,1039 size=700x572
2026-12-03 08:23:07 UTC  CROP  P16 P16_c01.jpg scan_box=606,1037,669,1094 size=700x633
2026-12-03 08:23:08 UTC  CROP  P17 P17_c01.jpg scan_box=715,1087,769,1142 size=687x700
2026-12-03 08:23:08 UTC  CROP  P18 P18_c01.jpg scan_box=984,957,1042,1020 size=644x700
2026-12-03 08:23:08 UTC  CROP  P19 P19_c01.jpg scan_box=924,1036,979,1091 size=700x700
2026-12-03 08:23:08 UTC  CROP  P20 P20_c01.jpg scan_box=923,1142,985,1209 size=648x700
2026-12-03 08:23:08 UTC  CROP  P21 P21_c01.jpg scan_box=765,1179,819,1231 size=700x674
2026-12-03 08:23:08 UTC  CROP  P22 P22_c01.jpg scan_box=950,1208,1025,1267 size=700x551
2026-12-03 08:23:08 UTC  CROP  P23 P23_c01.jpg scan_box=684,1241,749,1299 size=700x625
2026-12-03 08:23:08 UTC  CROP  P24 P24_c01.jpg scan_box=673,1300,741,1355 size=700x566
2026-12-03 08:24:18 UTC  CROP  P26 P26_c01.jpg scan_box=1242,831,1396,977 size=700x664
2026-12-03 08:24:19 UTC  CROP  P28 P28_c01.jpg scan_box=114,1215,624,1348 size=700x183 on=G03
2026-12-03 08:24:19 UTC  CROP  P29 P29_c01.jpg scan_box=319,1126,638,1207 size=700x178
2026-12-03 08:24:19 UTC  CROP  P30 P30_c01.jpg scan_box=36,1344,333,1473 size=700x304
2026-12-03 08:24:19 UTC  CROP  P31 P31_c01.jpg scan_box=705,1984,1288,2113 size=700x155
2026-12-03 08:24:19 UTC  CROP  P31 P31_c02.jpg scan_box=205,1528,632,1655 size=700x208
2026-12-03 08:24:19 UTC  CROP  P32 P32_c01.jpg scan_box=1355,26,1675,286 size=700x569 on=G01
2026-12-03 08:25:06 UTC  CROP  P28 P28_c02.jpg scan_box=326,1129,634,1187 size=700x132 on=G02
2026-12-03 08:25:06 UTC  CROP  P29 P29_c02.jpg scan_box=133,1211,622,1353 size=700x203
2026-12-03 08:25:07 UTC  CROP  P31 P31_c03.jpg scan_box=19,2045,619,2338 size=700x342
2026-12-03 08:25:07 UTC  CROP  P32 P32_c02.jpg scan_box=1503,144,1673,297 size=700x630 on=G01
2026-12-03 08:26:33 UTC  READINGS  places=31 letters=62 seen_sha256=7847c10fe748ec341c898bc5577443caf7cc0b11687db059d7dc1d872524c68a
2026-12-03 08:28:34 UTC  CROP  P31 P31_c04.jpg scan_box=850,2133,1297,2322 size=700x296
2026-12-03 08:28:34 UTC  CROP  P31 P31_c05.jpg scan_box=1055,1526,1504,1650 size=700x193
2026-12-03 08:34:36 UTC  APPLY  places=31 changed=10 page_sha256=be6644c436b4f780941e4525e49c11782337fe98e48b7c5f065001212c6ceabf answers_sha256=9551fe6174569adabcc490886d13f63453233e7243c14f5fba8a57b001660488 unknown_commands=0
2026-12-03 08:34:36 UTC  DONE  all conditions hold
```
