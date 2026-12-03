# How the run worked: Q57_19_57_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_19_57_099

Page: cote 57, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:09:21 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=34
2026-12-03 12:09:57 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=34
2026-12-03 12:11:24 UTC  CROP  P02 P02_c01.jpg scan_box=797,153,1128,238 size=700x180
2026-12-03 12:11:24 UTC  CROP  P04 P04_c01.jpg scan_box=745,235,1075,326 size=700x193
2026-12-03 12:11:24 UTC  CROP  P05 P05_c01.jpg scan_box=1298,275,1409,325 size=700x315
2026-12-03 12:11:24 UTC  CROP  P06 P06_c01.jpg scan_box=985,329,1146,396 size=700x291
2026-12-03 12:11:24 UTC  CROP  P07 P07_c01.jpg scan_box=1472,325,1623,400 size=700x348
2026-12-03 12:11:25 UTC  CROP  P08 P08_c01.jpg scan_box=757,388,1280,440 size=700x70
2026-12-03 12:11:25 UTC  CROP  P09 P09_c01.jpg scan_box=268,412,621,504 size=700x182
2026-12-03 12:11:25 UTC  CROP  P14 P14_c01.jpg scan_box=1151,799,1498,871 size=700x145
2026-12-03 12:11:25 UTC  CROP  P16 P16_c01.jpg scan_box=1024,866,1152,964 size=700x536
2026-12-03 12:11:25 UTC  CROP  P17 P17_c01.jpg scan_box=1449,861,1623,955 size=700x378
2026-12-03 12:11:25 UTC  CROP  P18 P18_c01.jpg scan_box=542,1039,785,1120 size=700x233
2026-12-03 12:11:25 UTC  CROP  P18 P18_c02.jpg scan_box=785,1030,1110,1113 size=700x179
2026-12-03 12:11:26 UTC  CROP  P20 P20_c01.jpg scan_box=622,1200,949,1284 size=700x180
2026-12-03 12:11:26 UTC  CROP  P21 P21_c01.jpg scan_box=1340,1185,1642,1270 size=700x197
2026-12-03 12:11:26 UTC  CROP  P22 P22_c01.jpg scan_box=523,1294,595,1376 size=615x700
2026-12-03 12:11:26 UTC  CROP  P23 P23_c01.jpg scan_box=660,1304,905,1377 size=700x209
2026-12-03 12:11:26 UTC  CROP  P23 P23_c02.jpg scan_box=910,1289,1164,1386 size=700x267
2026-12-03 12:11:26 UTC  CROP  P24 P24_c01.jpg scan_box=499,1403,573,1490 size=595x700
2026-12-03 12:11:27 UTC  CROP  P25 P25_c01.jpg scan_box=655,1400,1184,1477 size=700x102
2026-12-03 12:11:27 UTC  CROP  P26 P26_c01.jpg scan_box=1492,1543,1654,1619 size=700x328
2026-12-03 12:11:27 UTC  CROP  P27 P27_c01.jpg scan_box=846,1617,1181,1704 size=700x182
2026-12-03 12:11:27 UTC  CROP  P28 P28_c01.jpg scan_box=1283,1622,1416,1681 size=700x311
2026-12-03 12:11:27 UTC  CROP  P29 P29_c01.jpg scan_box=696,1712,941,1787 size=700x214
2026-12-03 12:11:27 UTC  CROP  P29 P29_c02.jpg scan_box=956,1712,1194,1790 size=700x229
2026-12-03 12:11:27 UTC  CROP  P29 P29_c03.jpg scan_box=1216,1699,1572,1790 size=700x179
2026-12-03 12:11:28 UTC  CROP  P30 P30_c01.jpg scan_box=1438,1782,1600,1855 size=700x315
2026-12-03 12:11:28 UTC  CROP  P31 P31_c01.jpg scan_box=911,1841,1218,1920 size=700x180
2026-12-03 12:11:28 UTC  CROP  P31 P31_c02.jpg scan_box=1220,1838,1512,1924 size=700x206
2026-12-03 12:11:28 UTC  CROP  P32 P32_c01.jpg scan_box=1146,1933,1289,2000 size=700x328
2026-12-03 12:11:28 UTC  CROP  P33 P33_c01.jpg scan_box=1484,1932,1628,1985 size=700x258
2026-12-03 12:11:28 UTC  CROP  P34 P34_c01.jpg scan_box=1426,1969,1668,2063 size=700x272
2026-12-03 12:11:29 UTC  CROP  P34 P34_c02.jpg scan_box=399,2063,485,2117 size=700x440
2026-12-03 12:11:29 UTC  CROP  P35 P35_c01.jpg scan_box=26,932,329,1327 size=537x700 on=G03
2026-12-03 12:11:29 UTC  CROP  P37 P37_c01.jpg scan_box=49,11,187,164 size=631x700 on=page.jpg
2026-12-03 12:13:18 UTC  CROP  P30 P30_c02.jpg scan_box=389,1858,475,1927 size=700x562 on=G04
2026-12-03 12:14:31 UTC  READINGS  places=28 letters=56 seen_sha256=0e0fef70b76ee554a746f4de0ce13091982e7eb0e2484ac9a91bf8b8c0d05868
2026-12-03 12:19:08 UTC  APPLY  places=28 changed=8 page_sha256=ac2c9de92bfb491c9bf5e2c51bced69254a80965ccfc579351559c74d7f1ebeb answers_sha256=430beea7925cb7faeeef45b6b71ffb99a6ae33cae0a6a1b33818e0706390a5d6 unknown_commands=0
2026-12-03 12:19:08 UTC  DONE  all conditions hold
2026-12-03 12:21:48 UTC  APPLY  places=28 changed=8 page_sha256=7f11d1e541b7a6d9f014dc0a9c02b281bca7c61bcfcec8089d42ef268c4cad61 answers_sha256=7aac14ce287cd31fa43dc096d06375765c4ee259005ac253cd871283eface7b4 unknown_commands=0
2026-12-03 12:21:48 UTC  DONE  all conditions hold
2026-12-03 12:28:41 UTC  DONE  all conditions hold
```
