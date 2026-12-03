# How the run worked: Q156x8_09_156-8_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_09_156-8_049

Page: cote 156-8, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 12:31:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:14:36 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=33
2026-12-03 12:15:49 UTC  CROP  P01 P01_c01.jpg scan_box=409,175,954,274 size=700x127
2026-12-03 12:15:50 UTC  CROP  P01 P01_c02.jpg scan_box=958,137,1347,266 size=700x232
2026-12-03 12:15:50 UTC  CROP  P02 P02_c01.jpg scan_box=704,270,837,323 size=700x279
2026-12-03 12:15:50 UTC  CROP  P04 P04_c01.jpg scan_box=402,348,881,428 size=700x117
2026-12-03 12:15:50 UTC  CROP  P05 P05_c01.jpg scan_box=654,398,1238,499 size=700x121
2026-12-03 12:15:50 UTC  CROP  P09 P09_c01.jpg scan_box=865,651,1421,750 size=700x125
2026-12-03 12:15:50 UTC  CROP  P12 P12_c01.jpg scan_box=710,771,890,847 size=700x296
2026-12-03 12:15:50 UTC  CROP  P14 P14_c01.jpg scan_box=653,857,1125,961 size=700x154
2026-12-03 12:15:51 UTC  CROP  P15 P15_c01.jpg scan_box=1426,841,1582,938 size=700x435
2026-12-03 12:15:51 UTC  CROP  P16 P16_c01.jpg scan_box=318,1152,515,1230 size=700x277
2026-12-03 12:16:16 UTC  CROP  P17 P17_c01.jpg scan_box=657,1131,958,1213 size=700x191
2026-12-03 12:16:16 UTC  CROP  P18 P18_c01.jpg scan_box=1102,1108,1383,1179 size=700x177
2026-12-03 12:16:16 UTC  CROP  P19 P19_c01.jpg scan_box=1387,1104,1514,1175 size=700x391
2026-12-03 12:16:16 UTC  CROP  P20 P20_c01.jpg scan_box=831,1205,1614,1301 size=700x86
2026-12-03 12:16:16 UTC  CROP  P20 P20_c02.jpg scan_box=1119,1285,1299,1362 size=700x299
2026-12-03 12:16:17 UTC  CROP  P21 P21_c01.jpg scan_box=1481,1282,1660,1363 size=700x317
2026-12-03 12:16:17 UTC  CROP  P22 P22_c01.jpg scan_box=637,1429,1295,1524 size=700x101
2026-12-03 12:16:17 UTC  CROP  P23 P23_c01.jpg scan_box=883,1508,1521,1588 size=700x88
2026-12-03 12:16:17 UTC  CROP  P24 P24_c01.jpg scan_box=586,1654,882,1739 size=700x201
2026-12-03 12:16:17 UTC  CROP  P25 P25_c01.jpg scan_box=316,1727,497,1812 size=700x329
2026-12-03 12:17:02 UTC  CROP  P26 P26_c01.jpg scan_box=1037,1702,1554,1798 size=700x130
2026-12-03 12:17:02 UTC  CROP  P27 P27_c01.jpg scan_box=1092,1793,1394,1879 size=700x199
2026-12-03 12:17:02 UTC  CROP  P28 P28_c01.jpg scan_box=1382,1788,1627,1868 size=700x229
2026-12-03 12:17:02 UTC  CROP  P29 P29_c01.jpg scan_box=357,1921,559,1997 size=700x263
2026-12-03 12:17:02 UTC  CROP  P31 P31_c01.jpg scan_box=1307,1976,1665,2066 size=700x176
2026-12-03 12:17:03 UTC  CROP  P32 P32_c01.jpg scan_box=718,2120,983,2210 size=700x238
2026-12-03 12:17:03 UTC  CROP  P32 P32_c02.jpg scan_box=1036,2105,1401,2210 size=700x201
2026-12-03 12:17:03 UTC  CROP  P33 P33_c01.jpg scan_box=579,2269,967,2344 size=700x135
2026-12-03 12:18:15 UTC  READINGS  places=25 letters=48 seen_sha256=02d3fd8c7aa2bee05605e00089569cbcce05d15032f52274d462e583e9a4e5d5
2026-12-03 12:22:20 UTC  CROP  P01 P01_c03.jpg scan_box=1191,181,1342,271 size=700x417
2026-12-03 12:22:20 UTC  CROP  P32 P32_c03.jpg scan_box=1302,2166,1587,2248 size=700x201
2026-12-03 12:22:44 UTC  CROP  P32 P32_c04.jpg scan_box=1443,2172,1665,2254 size=700x259
2026-12-03 12:25:16 UTC  APPLY  places=25 changed=13 page_sha256=8a30a944ad5947eb0c74000893ecaf495e7444bf87625aea9da29c297efef63a answers_sha256=a0c2eccc8fd2372cae946494b7eb748173a016efd5b76171bf4390b2ff3de9b1 unknown_commands=0
2026-12-03 12:25:17 UTC  DONE  all conditions hold
2026-12-03 12:31:59 UTC  DONE  all conditions hold
```
