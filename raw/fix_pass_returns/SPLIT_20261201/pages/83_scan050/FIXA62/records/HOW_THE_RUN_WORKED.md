# How the run worked: FIXA62_83_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA62_83_050

Page: cote 83, scan 50. Written by tools/done.py from out/progress.log, 2026-12-01 15:55:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## The log

```
2026-12-01 15:26:50 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=20
2026-12-01 15:27:25 UTC  CROP  P01 P01_c01.jpg scan_box=1479,207,1621,277 size=700x345
2026-12-01 15:27:26 UTC  CROP  P02 P02_c01.jpg scan_box=273,487,626,564 size=700x153
2026-12-01 15:27:26 UTC  CROP  P02 P02_c02.jpg scan_box=624,490,973,560 size=700x140
2026-12-01 15:27:27 UTC  CROP  P04 P04_c01.jpg scan_box=827,616,1077,688 size=700x202
2026-12-01 15:27:27 UTC  CROP  P05 P05_c01.jpg scan_box=1166,602,1488,681 size=700x172
2026-12-01 15:27:28 UTC  CROP  P06 P06_c01.jpg scan_box=655,726,787,792 size=700x350
2026-12-01 15:27:28 UTC  CROP  P07 P07_c01.jpg scan_box=1214,689,1291,781 size=586x700
2026-12-01 15:27:29 UTC  CROP  P08 P08_c01.jpg scan_box=1073,789,1230,867 size=700x348
2026-12-01 15:27:29 UTC  CROP  P11 P11_c01.jpg scan_box=759,926,1324,1029 size=700x128
2026-12-01 15:27:30 UTC  CROP  P11 P11_c02.jpg scan_box=864,888,1327,961 size=700x110
2026-12-01 15:27:30 UTC  CROP  P12 P12_c01.jpg scan_box=1128,1010,1350,1084 size=700x233
2026-12-01 15:27:32 UTC  CROP  P13 P13_c01.jpg scan_box=1156,1096,1448,1202 size=700x254
2026-12-01 15:27:32 UTC  CROP  P16 P16_c01.jpg scan_box=313,1597,1305,1759 size=700x114
2026-12-01 15:27:34 UTC  CROP  P17 P17_c01.jpg scan_box=836,1694,989,1809 size=700x526
2026-12-01 15:27:35 UTC  CROP  P18 P18_c01.jpg scan_box=1351,1667,1595,1786 size=700x341
2026-12-01 15:27:35 UTC  CROP  P19 P19_c01.jpg scan_box=750,1926,877,2000 size=700x408
2026-12-01 15:27:37 UTC  CROP  P20 P20_c01.jpg scan_box=1244,1892,1396,1980 size=700x405
2026-12-01 15:27:37 UTC  CROP  P21 P21_c01.jpg scan_box=282,2020,822,2114 size=700x122
2026-12-01 15:27:38 UTC  CROP  P23 P23_c01.jpg scan_box=1411,1999,1505,2076 size=700x573
2026-12-01 15:27:38 UTC  CROP  P25 P25_c01.jpg scan_box=1388,2166,1605,2258 size=700x297
2026-12-01 15:27:38 UTC  CROP  P27 P27_c01.jpg scan_box=777,2237,1156,2335 size=700x181
2026-12-01 15:27:39 UTC  CROP  P28 P28_c01.jpg scan_box=1219,2245,1351,2318 size=700x387
2026-12-01 15:27:39 UTC  CROP  P29 P29_c01.jpg scan_box=757,350,1252,558 size=700x294 on=page.jpg
2026-12-01 15:27:40 UTC  CROP  P29 P29_c02.jpg scan_box=1216,346,1667,546 size=700x310 on=page.jpg
2026-12-01 15:27:40 UTC  CROP  P30 P30_c01.jpg scan_box=15,641,251,1072 size=383x700 on=page.jpg
2026-12-01 15:30:53 UTC  CROP  P11 P11_c03.jpg scan_box=485,920,909,1029 size=700x180
2026-12-01 15:30:55 UTC  CROP  P11 P11_c04.jpg scan_box=1007,888,1341,990 size=700x214
2026-12-01 15:31:10 UTC  CROP  P29 P29_c03.jpg scan_box=756,356,1140,521 size=700x301 on=G02
2026-12-01 15:31:11 UTC  CROP  P29 P29_c04.jpg scan_box=1079,356,1446,520 size=700x313 on=G02
2026-12-01 15:31:13 UTC  CROP  P29 P29_c05.jpg scan_box=1343,376,1631,524 size=700x360 on=G02
2026-12-01 15:31:15 UTC  CROP  P29 P29_c06.jpg scan_box=940,461,1365,561 size=700x165 on=G02
2026-12-01 15:31:15 UTC  CROP  P28 P28_c02.jpg scan_box=1080,2150,1423,2327 size=700x361
2026-12-01 15:31:16 UTC  CROP  P06 P06_c02.jpg scan_box=1296,677,1530,778 size=700x302
2026-12-01 15:31:17 UTC  CROP  P13 P13_c02.jpg scan_box=1059,1096,1408,1189 size=700x187 on=G03
2026-12-01 15:32:18 UTC  READINGS  places=22 letters=38 seen_sha256=5e4351a0a95baca1e5d0de8d86a1e991679058970164fa78eddc1ff28ff16b83
2026-12-01 15:32:35 UTC  CROP  P05 P05_c02.jpg scan_box=1149,597,1499,694 size=700x194
2026-12-01 15:32:38 UTC  CROP  P20 P20_c02.jpg scan_box=1252,1903,1390,1997 size=700x477 on=G06
2026-12-01 15:32:40 UTC  CROP  P30 P30_c02.jpg scan_box=10,776,245,1057 size=585x700 on=G03
2026-12-01 15:32:42 UTC  CROP  P11 P11_c05.jpg scan_box=795,940,1297,1057 size=700x163 on=G03
2026-12-01 15:32:44 UTC  CROP  P17 P17_c02.jpg scan_box=832,1725,985,1809 size=700x384 on=G06
2026-12-01 15:32:47 UTC  CROP  P18 P18_c02.jpg scan_box=1425,1695,1535,1803 size=700x687 on=G06
2026-12-01 15:33:39 UTC  CROP  P11 P11_c06.jpg scan_box=1187,903,1308,972 size=700x399 on=G03
2026-12-01 15:33:39 UTC  CROP  P27 P27_c02.jpg scan_box=974,2157,1175,2335 size=700x620 on=G06
2026-12-01 15:33:40 UTC  CROP  P28 P28_c03.jpg scan_box=1115,2166,1300,2336 size=700x643 on=G06
2026-12-01 15:33:40 UTC  CROP  P30 P30_c03.jpg scan_box=25,804,243,948 size=700x462 on=G03
2026-12-01 15:33:41 UTC  CROP  P29 P29_c07.jpg scan_box=1050,493,1319,556 size=700x164 on=G02
2026-12-01 15:35:17 UTC  APPLY  places=22 changed=13 page_sha256=e75dd81e8ebabf42434a12d8843bde81445f8a869498b0ae6e8c707662730d51 answers_sha256=3b1e35d3a0fe37a755e91aef6acce7686a32cc17cf31bee3457df7417238c364 unknown_commands=0
2026-12-01 15:35:18 UTC  DONE  all conditions hold
2026-12-01 15:55:13 UTC  DONE  all conditions hold
```
