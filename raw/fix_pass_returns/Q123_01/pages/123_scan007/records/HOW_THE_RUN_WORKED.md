# How the run worked: Q123_01_123_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_01_123_007

Page: cote 123, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 12:06:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 12 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 32 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 19 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:57:53 UTC  PLACES  places=39 pictures=4 his=2 placed_by_map=50
2026-12-03 11:59:05 UTC  CROP  P01 P01_c01.jpg scan_box=1125,37,1271,111 size=700x355
2026-12-03 11:59:05 UTC  CROP  P02 P02_c01.jpg scan_box=236,175,301,269 size=484x700
2026-12-03 11:59:05 UTC  CROP  P04 P04_c01.jpg scan_box=243,271,359,342 size=700x428
2026-12-03 11:59:05 UTC  CROP  P05 P05_c01.jpg scan_box=753,248,905,310 size=700x286
2026-12-03 11:59:05 UTC  CROP  P06 P06_c01.jpg scan_box=1103,226,1243,293 size=700x335
2026-12-03 11:59:05 UTC  CROP  P07 P07_c01.jpg scan_box=930,296,1071,366 size=700x348
2026-12-03 11:59:06 UTC  CROP  P10 P10_c01.jpg scan_box=1132,372,1399,432 size=700x157 on=G01
2026-12-03 11:59:06 UTC  CROP  P13 P13_c01.jpg scan_box=1353,503,1512,574 size=700x313
2026-12-03 11:59:06 UTC  CROP  P14 P14_c01.jpg scan_box=252,609,444,680 size=700x259
2026-12-03 11:59:06 UTC  CROP  P15 P15_c01.jpg scan_box=798,612,916,662 size=700x297
2026-12-03 11:59:06 UTC  CROP  P17 P17_c01.jpg scan_box=333,695,429,751 size=700x408
2026-12-03 11:59:06 UTC  CROP  P20 P20_c01.jpg scan_box=909,729,1172,811 size=700x218
2026-12-03 11:59:07 UTC  CROP  P21 P21_c01.jpg scan_box=898,760,1050,851 size=700x419
2026-12-03 11:59:07 UTC  CROP  P23 P23_c01.jpg scan_box=1291,743,1368,821 size=691x700
2026-12-03 11:59:07 UTC  CROP  P26 P26_c01.jpg scan_box=479,865,539,946 size=519x700
2026-12-03 11:59:07 UTC  CROP  P28 P28_c01.jpg scan_box=1038,839,1099,916 size=555x700
2026-12-03 11:59:07 UTC  CROP  P30 P30_c01.jpg scan_box=937,967,1202,1058 size=700x240
2026-12-03 11:59:07 UTC  CROP  P33 P33_c01.jpg scan_box=1120,1163,1328,1224 size=700x205 on=G04
2026-12-03 11:59:07 UTC  CROP  P36 P36_c01.jpg scan_box=1214,1152,1453,1248 size=700x281 on=G04
2026-12-03 11:59:08 UTC  CROP  P37 P37_c01.jpg scan_box=1404,1175,1636,1255 size=700x241 on=G04
2026-12-03 11:59:08 UTC  CROP  P39 P39_c01.jpg scan_box=613,1426,1153,1544 size=700x153 on=G04
2026-12-03 11:59:08 UTC  CROP  P41 P41_c01.jpg scan_box=599,1558,965,1657 size=700x189
2026-12-03 11:59:08 UTC  CROP  P42 P42_c01.jpg scan_box=552,1626,1263,1725 size=700x97
2026-12-03 11:59:08 UTC  CROP  P48 P48_c01.jpg scan_box=586,2018,896,2090 size=700x163
2026-12-03 11:59:08 UTC  CROP  P51 P51_c01.jpg scan_box=16,950,363,1038 size=700x178 on=G03
2026-12-03 11:59:09 UTC  CROP  P52 P52_c01.jpg scan_box=19,1016,442,1299 size=700x468 on=G03
2026-12-03 11:59:09 UTC  CROP  P53 P53_c01.jpg scan_box=19,1669,447,1806 size=700x224 on=G04
2026-12-03 11:59:09 UTC  CROP  P55 P55_c01.jpg scan_box=17,1826,516,1980 size=700x216 on=G04
2026-12-03 11:59:09 UTC  CROP  P55 P55_c02.jpg scan_box=20,1959,532,2135 size=700x241 on=G04
2026-12-03 12:00:37 UTC  CROP  P11 P11_c01.jpg scan_box=243,478,329,531 size=700x431
2026-12-03 12:00:37 UTC  CROP  P16 P16_c01.jpg scan_box=1411,579,1626,642 size=700x205
2026-12-03 12:00:37 UTC  CROP  P25 P25_c01.jpg scan_box=1479,760,1649,844 size=700x346 on=G02
2026-12-03 12:00:37 UTC  CROP  P33 P33_c02.jpg scan_box=573,1233,743,1304 size=700x292 on=G04
2026-12-03 12:00:37 UTC  CROP  P38 P38_c01.jpg scan_box=585,1406,923,1482 size=700x157 on=G04
2026-12-03 12:00:37 UTC  CROP  P41 P41_c02.jpg scan_box=1084,1487,1331,1584 size=700x275
2026-12-03 12:00:38 UTC  CROP  P43 P43_c01.jpg scan_box=779,1675,1303,1750 size=700x100
2026-12-03 12:00:38 UTC  CROP  P49 P49_c01.jpg scan_box=1019,1994,1245,2074 size=700x248
2026-12-03 12:02:22 UTC  READINGS  places=39 letters=76 seen_sha256=ab66bbb58495e7e93766c571fb431178b689cf69ebd1703f4287c075be62804c
2026-12-03 12:04:16 UTC  CROP  P32 P32_c01.jpg scan_box=934,1074,1074,1161 size=700x435
2026-12-03 12:04:16 UTC  CROP  P33 P33_c03.jpg scan_box=1509,1116,1630,1187 size=700x411 on=G04
2026-12-03 12:04:17 UTC  CROP  P53 P53_c02.jpg scan_box=443,1143,521,1222 size=691x700 on=G03
2026-12-03 12:04:17 UTC  CROP  P55 P55_c03.jpg scan_box=78,2061,414,2132 size=700x148 on=G04
2026-12-03 12:04:17 UTC  CROP  X01 X01_c01.jpg scan_box=1257,166,1402,252 size=700x415 on=G01
2026-12-03 12:04:17 UTC  CROP  X02 X02_c01.jpg scan_box=1100,292,1346,385 size=700x265 on=G01
2026-12-03 12:04:17 UTC  CROP  X03 X03_c01.jpg scan_box=440,458,572,540 size=700x435 on=G02
2026-12-03 12:04:17 UTC  CROP  X04 X04_c01.jpg scan_box=1059,1196,1154,1288 size=700x678 on=G04
2026-12-03 12:06:37 UTC  APPLY  places=39 changed=20 page_sha256=c60442f1ad55d6296df5f3f85582f5335dd47dcb4730364f801c9e146d31faa4 answers_sha256=5d6825f21524d4677ad2d616af75de5fbfb45820d5097dc0a82b447e28666e0a unknown_commands=0
2026-12-03 12:06:37 UTC  DONE  all conditions hold
```
