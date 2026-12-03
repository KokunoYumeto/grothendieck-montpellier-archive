# How the run worked: Q97_03_97_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_03_97_013

Page: cote 97, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:37:59 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=36
2026-12-03 08:41:47 UTC  CROP  P01 P01_c01.jpg scan_box=86,78,326,173 size=700x277
2026-12-03 08:41:48 UTC  CROP  P02 P02_c01.jpg scan_box=1107,39,1273,172 size=700x561
2026-12-03 08:41:48 UTC  CROP  P03 P03_c01.jpg scan_box=1419,86,1517,161 size=700x536
2026-12-03 08:41:48 UTC  CROP  P04 P04_c01.jpg scan_box=834,164,1002,260 size=700x400
2026-12-03 08:41:48 UTC  CROP  P08 P08_c01.jpg scan_box=1147,373,1472,469 size=700x207
2026-12-03 08:41:48 UTC  CROP  P09 P09_c01.jpg scan_box=492,702,683,783 size=700x297
2026-12-03 08:41:48 UTC  CROP  P10 P10_c01.jpg scan_box=992,652,1213,733 size=700x257
2026-12-03 08:41:49 UTC  CROP  P11 P11_c01.jpg scan_box=853,744,1203,828 size=700x168
2026-12-03 08:41:49 UTC  CROP  P14 P14_c01.jpg scan_box=562,841,846,932 size=700x224
2026-12-03 08:41:49 UTC  CROP  P16 P16_c01.jpg scan_box=995,836,1186,904 size=700x249
2026-12-03 08:41:49 UTC  CROP  P17 P17_c01.jpg scan_box=1325,802,1469,877 size=700x365
2026-12-03 08:41:49 UTC  CROP  P18 P18_c01.jpg scan_box=536,936,877,1018 size=700x168
2026-12-03 08:41:49 UTC  CROP  P19 P19_c01.jpg scan_box=890,926,1052,1000 size=700x320
2026-12-03 08:41:49 UTC  CROP  P20 P20_c01.jpg scan_box=1164,1076,1426,1164 size=700x235
2026-12-03 08:41:50 UTC  CROP  P21 P21_c01.jpg scan_box=528,1215,749,1296 size=700x257
2026-12-03 08:41:50 UTC  CROP  P22 P22_c01.jpg scan_box=857,1172,980,1253 size=700x461
2026-12-03 08:41:50 UTC  CROP  P22 P22_c02.jpg scan_box=1004,1165,1129,1238 size=700x409
2026-12-03 08:41:50 UTC  CROP  P23 P23_c01.jpg scan_box=1337,1154,1479,1226 size=700x355
2026-12-03 08:41:50 UTC  CROP  P24 P24_c01.jpg scan_box=962,1259,1074,1344 size=700x531
2026-12-03 08:41:50 UTC  CROP  P25 P25_c01.jpg scan_box=1253,1232,1491,1313 size=700x238
2026-12-03 08:41:51 UTC  CROP  P28 P28_c01.jpg scan_box=752,1469,1009,1563 size=700x256
2026-12-03 08:41:51 UTC  CROP  P29 P29_c01.jpg scan_box=1133,1421,1641,1510 size=700x123
2026-12-03 08:41:51 UTC  CROP  P30 P30_c01.jpg scan_box=1243,1686,1315,1766 size=630x700
2026-12-03 08:41:51 UTC  CROP  P31 P31_c01.jpg scan_box=575,1905,659,1987 size=700x683
2026-12-03 08:41:51 UTC  CROP  P32 P32_c01.jpg scan_box=1259,1852,1626,1957 size=700x200
2026-12-03 08:41:51 UTC  CROP  P34 P34_c01.jpg scan_box=475,1993,803,2081 size=700x188
2026-12-03 08:41:51 UTC  CROP  P35 P35_c01.jpg scan_box=766,2002,1085,2091 size=700x195
2026-12-03 08:41:52 UTC  CROP  P36 P36_c01.jpg scan_box=786,2069,1038,2132 size=700x175
2026-12-03 08:44:55 UTC  CROP  P30 P30_c02.jpg scan_box=1247,1651,1318,1740 size=558x700
2026-12-03 08:44:55 UTC  CROP  P37 P37_c01.jpg scan_box=38,865,419,968 size=700x189 on=page.jpg
2026-12-03 08:44:55 UTC  CROP  P07 P07_c01.jpg scan_box=612,385,675,464 size=558x700
2026-12-03 08:46:36 UTC  CROP  P29 P29_c02.jpg scan_box=1469,1410,1652,1499 size=700x340
2026-12-03 08:46:36 UTC  CROP  P34 P34_c02.jpg scan_box=704,1995,837,2045 size=700x263
2026-12-03 08:48:52 UTC  READINGS  places=30 letters=60 seen_sha256=3ed2eb8e1bac639ea1a8cb182386d73d09be306ff144e4efc5bb607e78aa13e0
2026-12-03 09:04:07 UTC  APPLY  places=30 changed=14 page_sha256=1b6861b3334318b9b9ea4cecffc65cd28a2a513d6b3d2fcbe1144ed93e94bf9b answers_sha256=62a87b51ff413186998434ea590e8fab6cfd9ca2353f9f62862df119d68b1e28 unknown_commands=0
2026-12-03 09:04:07 UTC  DONE  all conditions hold
2026-12-03 09:05:28 UTC  APPLY  places=30 changed=15 page_sha256=9687b223001149330c9149db8ea9106f0a84ae3bef7aea192ce23c391e6023c0 answers_sha256=d94c77c3f14e42242d76815d59d45990d4ce166f335c5110c976d0e80d63ddbf unknown_commands=0
2026-12-03 09:05:29 UTC  DONE  all conditions hold
2026-12-03 09:06:16 UTC  DONE  all conditions hold
```
