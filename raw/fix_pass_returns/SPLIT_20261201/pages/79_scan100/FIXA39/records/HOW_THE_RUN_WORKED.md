# How the run worked: FIXA39_79_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA39_79_100

Page: cote 79, scan 100. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:25:21 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-01 15:28:13 UTC  CROP  P01 P01_c01.jpg scan_box=919,175,1040,273 size=700x567
2026-12-01 15:28:13 UTC  CROP  P01 P01_c02.jpg scan_box=1080,173,1312,274 size=700x305
2026-12-01 15:28:13 UTC  CROP  P01 P01_c03.jpg scan_box=876,292,1131,390 size=700x269
2026-12-01 15:28:13 UTC  CROP  P02 P02_c01.jpg scan_box=371,562,567,633 size=700x254
2026-12-01 15:28:13 UTC  CROP  P03 P03_c01.jpg scan_box=1180,787,1323,867 size=700x392
2026-12-01 15:28:13 UTC  CROP  P03 P03_c02.jpg scan_box=583,933,787,1013 size=700x275
2026-12-01 15:28:13 UTC  CROP  P03 P03_c03.jpg scan_box=1098,1187,1325,1300 size=700x348
2026-12-01 15:28:13 UTC  CROP  P04 P04_c01.jpg scan_box=1140,1456,1240,1551 size=700x665
2026-12-01 15:28:13 UTC  CROP  P05 P05_c01.jpg scan_box=914,1501,1589,1642 size=700x146
2026-12-01 15:28:13 UTC  CROP  P06 P06_c01.jpg scan_box=799,1703,900,1793 size=700x624
2026-12-01 15:28:13 UTC  CROP  P07 P07_c01.jpg scan_box=752,1809,854,1905 size=700x659
2026-12-01 15:28:13 UTC  CROP  P08 P08_c01.jpg scan_box=586,1932,700,2043 size=700x682
2026-12-01 15:28:13 UTC  CROP  P09 P09_c01.jpg scan_box=1440,2001,1552,2076 size=700x469
2026-12-01 15:28:13 UTC  CROP  P10 P10_c01.jpg scan_box=569,2103,683,2205 size=700x626
2026-12-01 15:28:13 UTC  CROP  P11 P11_c01.jpg scan_box=691,2212,986,2314 size=700x242
2026-12-01 15:28:13 UTC  CROP  P11 P11_c02.jpg scan_box=1009,2180,1266,2289 size=700x297
2026-12-01 15:28:13 UTC  CROP  P11 P11_c03.jpg scan_box=1253,2172,1420,2276 size=700x436
2026-12-01 15:28:13 UTC  CROP  P11 P11_c04.jpg scan_box=959,2245,1477,2340 size=700x128
2026-12-01 15:28:13 UTC  CROP  P11 P11_c05.jpg scan_box=1296,2232,1646,2349 size=700x234
2026-12-01 15:28:44 UTC  CROP  P05 P05_c02.jpg scan_box=1308,1505,1566,1585 size=700x217
2026-12-01 15:28:44 UTC  CROP  P11 P11_c06.jpg scan_box=961,2269,1255,2343 size=700x176
2026-12-01 15:28:44 UTC  CROP  P11 P11_c07.jpg scan_box=1177,2277,1492,2344 size=700x149
2026-12-01 15:28:44 UTC  CROP  P11 P11_c08.jpg scan_box=1468,2241,1648,2345 size=700x404
2026-12-01 15:28:44 UTC  CROP  P01 P01_c04.jpg scan_box=1080,176,1141,267 size=469x700
2026-12-01 15:29:09 UTC  READINGS  places=11 letters=15 seen_sha256=d2b39dc33aefeaae3d8ef2f2d8f32031a5901f6e837c9dc85cee425979d6fffa
2026-12-01 15:29:57 UTC  CROP  P01 P01_c05.jpg scan_box=1074,165,1155,271 size=535x700
2026-12-01 15:29:57 UTC  CROP  P10 P10_c02.jpg scan_box=631,2117,678,2175 size=567x700
2026-12-01 15:29:57 UTC  CROP  P11 P11_c09.jpg scan_box=1143,2201,1224,2271 size=700x605
2026-12-01 15:29:57 UTC  CROP  P03 P03_c04.jpg scan_box=538,812,762,911 size=700x309
2026-12-01 15:29:57 UTC  CROP  P11 P11_c10.jpg scan_box=962,2278,1092,2327 size=700x264
2026-12-01 15:29:57 UTC  CROP  P05 P05_c03.jpg scan_box=1377,1502,1557,1580 size=700x303
2026-12-01 15:30:21 UTC  CROP  P03 P03_c05.jpg scan_box=760,814,902,906 size=700x454
2026-12-01 15:30:42 UTC  CROP  P03 P03_c06.jpg scan_box=952,430,1064,495 size=700x406 on=G02
2026-12-01 15:30:42 UTC  CROP  P03 P03_c07.jpg scan_box=649,1494,753,1554 size=700x404 on=G04
2026-12-01 15:31:42 UTC  APPLY  places=11 changed=3 page_sha256=5aee0be71a3a57d820acc42dd89792928b8635b1a67e36de6bf070347d54c9a0 answers_sha256=4ee70b73aa5c9b32c719400a0493b1a83addc131de8d2b61c574424a1c873fc4 unknown_commands=0
2026-12-01 15:31:42 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
2026-12-01 15:45:50 UTC  DONE  all conditions hold
```
