# How the run worked: Q29_25_29_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_25_29_166

Page: cote 29, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 12:27:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:21:36 UTC  PLACES  places=26 pictures=4 his=5 placed_by_map=34
2026-12-03 12:22:47 UTC  CROP  P01 P01_c01.jpg scan_box=323,267,603,354 size=700x218
2026-12-03 12:22:47 UTC  CROP  P05 P05_c01.jpg scan_box=988,378,1175,436 size=700x217
2026-12-03 12:22:47 UTC  CROP  P06 P06_c01.jpg scan_box=1302,351,1402,473 size=574x700
2026-12-03 12:22:47 UTC  CROP  P07 P07_c01.jpg scan_box=1450,356,1624,444 size=700x354
2026-12-03 12:22:47 UTC  CROP  P08 P08_c01.jpg scan_box=762,701,1241,783 size=700x120
2026-12-03 12:22:47 UTC  CROP  P10 P10_c01.jpg scan_box=641,812,788,901 size=700x424
2026-12-03 12:22:48 UTC  CROP  P10 P10_c02.jpg scan_box=1197,818,1490,896 size=700x186
2026-12-03 12:22:48 UTC  CROP  P11 P11_c01.jpg scan_box=449,996,589,1058 size=700x310
2026-12-03 12:22:48 UTC  CROP  P13 P13_c01.jpg scan_box=1286,939,1535,1027 size=700x247
2026-12-03 12:22:48 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1043,1484,1109 size=700x353
2026-12-03 12:22:48 UTC  CROP  P17 P17_c01.jpg scan_box=1033,1138,1357,1268 size=700x281
2026-12-03 12:22:48 UTC  CROP  P17 P17_c02.jpg scan_box=1358,1118,1667,1261 size=700x324
2026-12-03 12:22:49 UTC  CROP  P18 P18_c01.jpg scan_box=843,1273,1119,1373 size=700x254
2026-12-03 12:22:49 UTC  CROP  P19 P19_c01.jpg scan_box=1434,1323,1533,1402 size=700x559
2026-12-03 12:22:49 UTC  CROP  P20 P20_c01.jpg scan_box=1219,1421,1320,1502 size=700x561
2026-12-03 12:22:49 UTC  CROP  P21 P21_c01.jpg scan_box=1396,1412,1484,1489 size=700x612
2026-12-03 12:22:49 UTC  CROP  P26 P26_c01.jpg scan_box=1196,1741,1586,1880 size=700x249
2026-12-03 12:22:49 UTC  CROP  P27 P27_c01.jpg scan_box=592,1900,1026,2010 size=700x177
2026-12-03 12:22:50 UTC  CROP  P29 P29_c01.jpg scan_box=1161,2052,1350,2122 size=700x259
2026-12-03 12:22:50 UTC  CROP  P30 P30_c01.jpg scan_box=546,2160,753,2243 size=700x281
2026-12-03 12:22:50 UTC  CROP  P31 P31_c01.jpg scan_box=982,2153,1145,2213 size=700x258
2026-12-03 12:22:50 UTC  CROP  P33 P33_c01.jpg scan_box=1141,2203,1312,2276 size=700x299
2026-12-03 12:22:50 UTC  CROP  P34 P34_c01.jpg scan_box=1336,2215,1664,2286 size=700x152
2026-12-03 12:22:50 UTC  CROP  P35 P35_c01.jpg scan_box=89,1530,395,1611 size=700x185 on=G03
2026-12-03 12:22:51 UTC  CROP  P36 P36_c01.jpg scan_box=211,1608,442,1788 size=700x545 on=G03
2026-12-03 12:24:10 UTC  READINGS  places=26 letters=52 seen_sha256=e0656243eac2c0af12037664770628abcbb82403e4e76aa2f8357f9a289216e9
2026-12-03 12:25:21 UTC  CROP  P07 P07_c02.jpg scan_box=346,482,1657,603 size=700x65 on=page.jpg
2026-12-03 12:25:21 UTC  CROP  P28 P28_c01.jpg scan_box=1382,1909,1662,1983 size=700x185 on=G04
2026-12-03 12:26:11 UTC  CROP  P36 P36_c02.jpg scan_box=583,1884,1066,2017 size=700x193 on=G03
2026-12-03 12:27:36 UTC  APPLY  places=26 changed=13 page_sha256=9d54d55f95ed26cf469453db96234e106c1d37364ca06716779c42fd827c450e answers_sha256=ed1836c66c038ced61d3c537d85fe9198ffcb1584725cc36a2ea37992a699f41 unknown_commands=0
2026-12-03 12:27:36 UTC  DONE  all conditions hold
```
