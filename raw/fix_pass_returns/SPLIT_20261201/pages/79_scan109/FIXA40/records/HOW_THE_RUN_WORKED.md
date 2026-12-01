# How the run worked: FIXA40_79_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_109

Page: cote 79, scan 109. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:49 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=19
2026-12-01 15:22:11 UTC  CROP  P01 P01_c01.jpg scan_box=424,53,635,163 size=700x365
2026-12-01 15:22:11 UTC  CROP  P01 P01_c02.jpg scan_box=737,80,840,168 size=700x598
2026-12-01 15:22:12 UTC  CROP  P02 P02_c01.jpg scan_box=870,221,996,313 size=700x511
2026-12-01 15:22:13 UTC  CROP  P04 P04_c01.jpg scan_box=595,388,946,487 size=700x197
2026-12-01 15:22:14 UTC  CROP  P04 P04_c02.jpg scan_box=575,512,773,597 size=700x301
2026-12-01 15:22:15 UTC  CROP  P04 P04_c03.jpg scan_box=888,493,1130,594 size=700x292
2026-12-01 15:22:15 UTC  CROP  P04 P04_c04.jpg scan_box=1140,480,1361,594 size=700x361
2026-12-01 15:22:16 UTC  CROP  P05 P05_c01.jpg scan_box=471,805,578,921 size=646x700
2026-12-01 15:22:17 UTC  CROP  P06 P06_c01.jpg scan_box=294,954,423,1057 size=700x559
2026-12-01 15:22:19 UTC  CROP  P07 P07_c01.jpg scan_box=1197,904,1303,1002 size=700x647
2026-12-01 15:22:20 UTC  CROP  P08 P08_c01.jpg scan_box=610,1187,789,1287 size=700x391
2026-12-01 15:22:22 UTC  CROP  P08 P08_c02.jpg scan_box=844,1164,1019,1278 size=700x456
2026-12-01 15:22:23 UTC  CROP  P08 P08_c03.jpg scan_box=1003,1308,1115,1386 size=700x488
2026-12-01 15:22:24 UTC  CROP  P08 P08_c04.jpg scan_box=1545,1248,1667,1347 size=700x568
2026-12-01 15:22:25 UTC  CROP  P09 P09_c01.jpg scan_box=292,1611,435,1741 size=700x636
2026-12-01 15:22:26 UTC  CROP  P10 P10_c01.jpg scan_box=1230,1514,1594,1611 size=700x187
2026-12-01 15:22:27 UTC  CROP  P11 P11_c01.jpg scan_box=1016,1626,1414,1743 size=700x206
2026-12-01 15:22:27 UTC  CROP  P12 P12_c01.jpg scan_box=1031,1735,1180,1844 size=700x512
2026-12-01 15:22:28 UTC  CROP  P13 P13_c01.jpg scan_box=239,1973,403,2053 size=700x341
2026-12-01 15:22:28 UTC  CROP  P14 P14_c01.jpg scan_box=589,1988,821,2099 size=700x335
2026-12-01 15:22:29 UTC  CROP  P14 P14_c02.jpg scan_box=936,1970,1312,2108 size=700x257
2026-12-01 15:22:29 UTC  CROP  P14 P14_c03.jpg scan_box=1315,1938,1482,2050 size=700x469
2026-12-01 15:22:29 UTC  CROP  P16 P16_c01.jpg scan_box=592,2079,860,2159 size=700x209
2026-12-01 15:22:30 UTC  CROP  P17 P17_c01.jpg scan_box=1059,2107,1221,2216 size=700x471
2026-12-01 15:22:30 UTC  CROP  P18 P18_c01.jpg scan_box=402,2238,772,2319 size=700x153
2026-12-01 15:22:32 UTC  CROP  P19 P19_c01.jpg scan_box=781,2228,908,2306 size=700x430
2026-12-01 15:22:34 UTC  CROP  P21 P21_c01.jpg scan_box=430,86,645,178 size=700x300
2026-12-01 15:22:37 UTC  CROP  P22 P22_c01.jpg scan_box=0,35,697,613 size=700x580 on=page.jpg
2026-12-01 15:22:38 UTC  CROP  P20 P20_c01.jpg scan_box=0,1222,653,1804 size=700x624 on=page.jpg
2026-12-01 15:22:39 UTC  CROP  P22 P22_c02.jpg scan_box=15,1493,721,2035 size=700x537 on=page.jpg
2026-12-01 15:23:52 UTC  READINGS  places=22 letters=37 seen_sha256=08943986b33686e3634bccd55d36f3828f28bbca97a40869d9d029697538731c
2026-12-01 15:24:15 UTC  CROP  P04 P04_c05.jpg scan_box=643,615,1124,700 size=700x124
2026-12-01 15:24:15 UTC  CROP  P05 P05_c02.jpg scan_box=479,816,1020,903 size=700x113
2026-12-01 15:24:16 UTC  CROP  P08 P08_c05.jpg scan_box=983,1296,1573,1386 size=700x107
2026-12-01 15:24:16 UTC  CROP  P09 P09_c02.jpg scan_box=1466,1424,1654,1523 size=700x369
2026-12-01 15:24:17 UTC  CROP  P09 P09_c03.jpg scan_box=239,1600,447,1720 size=700x404
2026-12-01 15:24:17 UTC  CROP  P10 P10_c02.jpg scan_box=1483,1505,1648,1582 size=700x327
2026-12-01 15:24:18 UTC  CROP  P11 P11_c02.jpg scan_box=1128,1617,1606,1734 size=700x171
2026-12-01 15:24:18 UTC  CROP  P16 P16_c02.jpg scan_box=543,2082,1333,2225 size=700x127
2026-12-01 15:24:19 UTC  CROP  P17 P17_c02.jpg scan_box=962,1962,1345,2105 size=700x261
2026-12-01 15:24:20 UTC  CROP  P19 P19_c02.jpg scan_box=781,2213,998,2308 size=700x306
2026-12-01 15:24:20 UTC  CROP  P21 P21_c02.jpg scan_box=11,270,538,605 size=700x445 on=page.jpg
2026-12-01 15:24:20 UTC  CROP  P22 P22_c03.jpg scan_box=15,1560,458,1943 size=700x605 on=page.jpg
2026-12-01 15:25:45 UTC  APPLY  places=22 changed=7 page_sha256=b596422d97ca80083a678ad46b7a4b07d4e6d41eb2bfdecd8d78460c27f98736 answers_sha256=8848d7a17938be784fd5d7ae007c6c2c4f2263d8e0e2f7812f6f4dc5d6b27625 unknown_commands=0
2026-12-01 15:26:09 UTC  APPLY  places=22 changed=7 page_sha256=46206c7f87bd8e6dc96a567e3c2f06d317849c02ac3de8fa58a0a842bdc8595b answers_sha256=e0b9f2c916e7266247c22c1bee7ec306da523d2cea1c9c88cae89489d5b8145b unknown_commands=0
2026-12-01 15:26:10 UTC  DONE  all conditions hold
2026-12-01 15:46:26 UTC  DONE  all conditions hold
```
