# How the run worked: Q29_10_29_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_10_29_056

Page: cote 29, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 11:49:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 17 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:54 UTC  PLACES  places=23 pictures=5 his=2 placed_by_map=31
2026-12-03 11:44:51 UTC  CROP  P01 P01_c01.jpg scan_box=295,83,457,183 size=700x432
2026-12-03 11:44:51 UTC  CROP  P02 P02_c01.jpg scan_box=1122,123,1245,191 size=700x387
2026-12-03 11:44:51 UTC  CROP  P03 P03_c01.jpg scan_box=861,188,1145,273 size=700x210
2026-12-03 11:44:51 UTC  CROP  P04 P04_c01.jpg scan_box=1406,268,1611,342 size=700x253
2026-12-03 11:44:52 UTC  CROP  P07 P07_c01.jpg scan_box=1090,301,1396,441 size=700x320
2026-12-03 11:44:52 UTC  CROP  P12 P12_c01.jpg scan_box=473,836,769,935 size=700x234
2026-12-03 11:44:52 UTC  CROP  P13 P13_c01.jpg scan_box=1192,805,1365,897 size=700x372
2026-12-03 11:44:52 UTC  CROP  P14 P14_c01.jpg scan_box=468,966,599,1066 size=700x534
2026-12-03 11:44:53 UTC  CROP  P15 P15_c01.jpg scan_box=438,1130,615,1240 size=700x435
2026-12-03 11:44:53 UTC  CROP  P16 P16_c01.jpg scan_box=1454,1094,1645,1175 size=700x297
2026-12-03 11:44:53 UTC  CROP  P18 P18_c01.jpg scan_box=489,1334,646,1429 size=700x424
2026-12-03 11:44:53 UTC  CROP  P19 P19_c01.jpg scan_box=1336,1273,1493,1371 size=700x437
2026-12-03 11:44:53 UTC  CROP  P20 P20_c01.jpg scan_box=1400,1355,1597,1442 size=700x309
2026-12-03 11:44:54 UTC  CROP  P23 P23_c01.jpg scan_box=348,1636,459,1719 size=700x523
2026-12-03 11:44:54 UTC  CROP  P24 P24_c01.jpg scan_box=850,1602,1262,1691 size=700x151
2026-12-03 11:44:54 UTC  CROP  P25 P25_c01.jpg scan_box=1325,1684,1481,1756 size=700x323
2026-12-03 11:44:54 UTC  CROP  P27 P27_c01.jpg scan_box=1184,1783,1253,1847 size=700x649
2026-12-03 11:44:54 UTC  CROP  P28 P28_c01.jpg scan_box=1053,1866,1126,1934 size=700x652
2026-12-03 11:44:55 UTC  CROP  P31 P31_c01.jpg scan_box=1045,1956,1155,2026 size=700x445
2026-12-03 11:46:06 UTC  READINGS  places=23 letters=46 seen_sha256=db4ae4f6096180e714dfde024a362d43fd89a771577e229fddc585e454d3d5b0
2026-12-03 11:47:11 UTC  CROP  X01 X01_c01.jpg scan_box=1183,318,1349,429 size=700x468 on=G01
2026-12-03 11:47:11 UTC  CROP  X02 X02_c01.jpg scan_box=662,1607,835,1692 size=700x344 on=G04
2026-12-03 11:47:11 UTC  CROP  P12 P12_c02.jpg scan_box=325,835,769,935 size=700x158
2026-12-03 11:47:11 UTC  CROP  X03 X03_c01.jpg scan_box=600,1238,963,1325 size=700x168 on=G03
2026-12-03 11:47:11 UTC  CROP  X04 X04_c01.jpg scan_box=1133,1037,1380,1119 size=700x232 on=G03
2026-12-03 11:49:19 UTC  APPLY  places=23 changed=4 page_sha256=a3a0b937980cd493a34491ee75f9f79a6e7a0ccea91e4b820cb87396549d3c59 answers_sha256=2540b1db05135f159fe7c0c7b9eb9dc3f0a901127ccb3ec830854f7f808145c2 unknown_commands=0
2026-12-03 11:49:19 UTC  DONE  all conditions hold
```
