# How the run worked: FIXS09_34_055

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_055

Page: cote 34, scan 55. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 13 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 3 |
| PLAIN | 6 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 23 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:24:30 UTC  PLACES  places=36 pictures=8 his=0 placed_by_map=0
2026-12-01 10:25:21 UTC  CROP  P01 P01_c01.jpg scan_box=550,34,950,152 size=700x206 on=page.jpg
2026-12-01 10:25:21 UTC  CROP  P01 P01_c02.jpg scan_box=942,26,1394,152 size=700x195 on=page.jpg
2026-12-01 10:25:22 UTC  CROP  P01 P01_c03.jpg scan_box=1356,64,1664,152 size=700x200 on=page.jpg
2026-12-01 10:25:22 UTC  CROP  P01 P01_c04.jpg scan_box=205,129,767,216 size=700x108 on=page.jpg
2026-12-01 10:25:22 UTC  CROP  P02 P02_c01.jpg scan_box=1134,128,1304,194 size=700x272
2026-12-01 10:25:23 UTC  CROP  P03 P03_c01.jpg scan_box=1091,198,1309,283 size=700x273
2026-12-01 10:25:23 UTC  CROP  P03 P03_c02.jpg scan_box=1298,198,1432,278 size=700x418
2026-12-01 10:25:23 UTC  CROP  P06 P06_c01.jpg scan_box=238,373,481,452 size=700x228
2026-12-01 10:25:23 UTC  CROP  P07 P07_c01.jpg scan_box=604,354,1110,441 size=700x120
2026-12-01 10:25:24 UTC  CROP  P08 P08_c01.jpg scan_box=1467,341,1562,408 size=700x494
2026-12-01 10:25:24 UTC  CROP  P09 P09_c01.jpg scan_box=480,438,725,536 size=700x280
2026-12-01 10:25:24 UTC  CROP  P12 P12_c01.jpg scan_box=250,668,319,740 size=671x700
2026-12-01 10:25:24 UTC  CROP  P14 P14_c01.jpg scan_box=997,648,1101,715 size=700x451 on=G02
2026-12-01 10:25:25 UTC  CROP  P16 P16_c01.jpg scan_box=1443,861,1621,928 size=700x263
2026-12-01 10:25:25 UTC  CROP  P17 P17_c01.jpg scan_box=646,959,830,1023 size=700x243
2026-12-01 10:25:25 UTC  CROP  P18 P18_c01.jpg scan_box=1127,912,1483,1001 size=700x175
2026-12-01 10:25:26 UTC  CROP  P19 P19_c01.jpg scan_box=775,964,1005,1051 size=700x265
2026-12-01 10:25:26 UTC  CROP  P19 P19_c02.jpg scan_box=1397,959,1632,1028 size=700x206
2026-12-01 10:25:26 UTC  CROP  P20 P20_c01.jpg scan_box=616,1028,1069,1131 size=700x159
2026-12-01 10:25:26 UTC  CROP  P20 P20_c02.jpg scan_box=1058,1018,1639,1120 size=700x123
2026-12-01 10:25:27 UTC  CROP  P20 P20_c03.jpg scan_box=269,1120,816,1178 size=700x74
2026-12-01 10:25:27 UTC  CROP  P22 P22_c01.jpg scan_box=695,1244,769,1309 size=700x615
2026-12-01 10:25:27 UTC  CROP  P24 P24_c01.jpg scan_box=781,1322,855,1390 size=700x643
2026-12-01 10:25:28 UTC  CROP  P25 P25_c01.jpg scan_box=868,1313,1138,1375 size=700x161
2026-12-01 10:25:28 UTC  CROP  P25 P25_c02.jpg scan_box=1126,1309,1452,1404 size=700x204
2026-12-01 10:25:28 UTC  CROP  P27 P27_c01.jpg scan_box=799,1496,879,1577 size=691x700
2026-12-01 10:25:29 UTC  CROP  P30 P30_c01.jpg scan_box=1172,1612,1367,1692 size=700x287
2026-12-01 10:25:29 UTC  CROP  P31 P31_c01.jpg scan_box=822,1778,1014,1841 size=700x230
2026-12-01 10:25:29 UTC  CROP  P34 P34_c01.jpg scan_box=644,1947,789,2004 size=700x275
2026-12-01 10:25:30 UTC  CROP  P35 P35_c01.jpg scan_box=1062,1903,1358,1970 size=700x158
2026-12-01 10:25:30 UTC  CROP  P36 P36_c01.jpg scan_box=1098,2033,1271,2119 size=700x348
2026-12-01 10:26:22 UTC  READINGS  places=36 letters=59 seen_sha256=9bdd0ababee3bb78ab4193a1604d2349c7e9f042c992eebbb0768594fd1d5129
2026-12-01 10:27:13 UTC  CROP  P01 P01_c05.jpg scan_box=915,11,1219,103 size=700x212 on=page.jpg
2026-12-01 10:27:13 UTC  CROP  P19 P19_c03.jpg scan_box=193,1109,494,1196 size=700x202 on=page.jpg
2026-12-01 10:27:13 UTC  CROP  P28 P28_c01.jpg scan_box=1131,1540,1379,1609 size=700x195
2026-12-01 10:27:13 UTC  CROP  P29 P29_c01.jpg scan_box=254,1653,581,1730 size=700x165
2026-12-01 10:27:13 UTC  CROP  P32 P32_c01.jpg scan_box=1128,1736,1261,1823 size=700x458
2026-12-01 10:28:23 UTC  APPLY  places=36 changed=22 page_sha256=1017589c2da9c1eb931f1293a75a948c761d820c76a34ee3bcc3224bde77c893 answers_sha256=feef9de48339ee9302003b0b5cde17e5bbda93dd8e4cd07d1f94540747ee8686 unknown_commands=0
2026-12-01 10:28:23 UTC  DONE  all conditions hold
2026-12-01 10:28:45 UTC  APPLY  places=36 changed=22 page_sha256=b5985d46e7c215147baf38a4563fdf9102edbeb433b68b99d1cf9ae0c162f885 answers_sha256=40083e5aa4f970d1ff4460b1be4d7ed50b1562a71b60fbf3a31c64de1115e4f5 unknown_commands=0
2026-12-01 10:28:45 UTC  DONE  all conditions hold
2026-12-01 15:18:05 UTC  DONE  all conditions hold
```
