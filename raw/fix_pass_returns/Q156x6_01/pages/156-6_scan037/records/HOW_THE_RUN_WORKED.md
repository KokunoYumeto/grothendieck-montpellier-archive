# How the run worked: Q156x6_01_156-6_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_01_156-6_037

Page: cote 156-6, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 09:01:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 43 place pictures, 17 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

43 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 3 |
| open | 13 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 30 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 25 |
| kept, without a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:52:28 UTC  PLACES  places=43 pictures=7 his=17 placed_by_map=35
2026-12-03 08:53:17 UTC  CROP  P01 P01_c01.jpg scan_box=1403,63,1491,131 size=700x541
2026-12-03 08:53:17 UTC  CROP  P03 P03_c01.jpg scan_box=878,269,963,342 size=700x601
2026-12-03 08:53:17 UTC  CROP  P04 P04_c01.jpg scan_box=419,424,563,486 size=700x301
2026-12-03 08:53:18 UTC  CROP  P05 P05_c01.jpg scan_box=569,426,669,483 size=700x399
2026-12-03 08:53:18 UTC  CROP  P06 P06_c01.jpg scan_box=636,411,711,479 size=700x635
2026-12-03 08:53:18 UTC  CROP  P07 P07_c01.jpg scan_box=764,390,946,471 size=700x312
2026-12-03 08:53:18 UTC  CROP  P08 P08_c01.jpg scan_box=348,486,404,547 size=643x700
2026-12-03 08:53:18 UTC  CROP  P09 P09_c01.jpg scan_box=410,473,611,532 size=700x205
2026-12-03 08:53:18 UTC  CROP  P10 P10_c01.jpg scan_box=720,458,888,521 size=700x262
2026-12-03 08:53:19 UTC  CROP  P11 P11_c01.jpg scan_box=366,555,418,610 size=662x700
2026-12-03 08:53:19 UTC  CROP  P12 P12_c01.jpg scan_box=414,538,617,608 size=700x241
2026-12-03 08:53:19 UTC  CROP  P13 P13_c01.jpg scan_box=759,526,945,601 size=700x282
2026-12-03 08:53:19 UTC  CROP  P14 P14_c01.jpg scan_box=355,608,423,679 size=670x700
2026-12-03 08:53:19 UTC  CROP  P15 P15_c01.jpg scan_box=417,604,980,674 size=700x87
2026-12-03 08:53:19 UTC  CROP  P16 P16_c01.jpg scan_box=291,654,931,734 size=700x88 on=page.jpg
2026-12-03 08:53:19 UTC  CROP  P16 P16_c02.jpg scan_box=1242,546,1374,682 size=679x700 on=page.jpg
2026-12-03 08:53:20 UTC  CROP  P17 P17_c01.jpg scan_box=288,1024,686,1098 size=700x130 on=G02
2026-12-03 08:53:20 UTC  CROP  P18 P18_c01.jpg scan_box=352,1158,455,1237 size=700x537
2026-12-03 08:53:20 UTC  CROP  P19 P19_c01.jpg scan_box=1126,1079,1522,1171 size=700x163
2026-12-03 08:53:20 UTC  CROP  P22 P22_c01.jpg scan_box=664,1283,1003,1408 size=700x258
2026-12-03 08:53:20 UTC  CROP  P23 P23_c01.jpg scan_box=451,1613,1026,1703 size=700x110
2026-12-03 08:53:20 UTC  CROP  P24 P24_c01.jpg scan_box=975,1649,1213,1714 size=700x191
2026-12-03 08:53:21 UTC  CROP  P26 P26_c01.jpg scan_box=1355,1531,1654,1610 size=700x185 on=G03
2026-12-03 08:53:21 UTC  CROP  P28 P28_c01.jpg scan_box=831,1678,1374,1772 size=700x121 on=G03
2026-12-03 08:53:21 UTC  CROP  P29 P29_c01.jpg scan_box=460,1754,938,1829 size=700x110
2026-12-03 08:53:21 UTC  CROP  P29 P29_c02.jpg scan_box=924,1736,1397,1850 size=700x169
2026-12-03 08:53:21 UTC  CROP  P38 P38_c01.jpg scan_box=621,1879,1074,1974 size=700x147
2026-12-03 08:53:21 UTC  CROP  P39 P39_c01.jpg scan_box=253,1988,515,2048 size=700x160
2026-12-03 08:53:22 UTC  CROP  P40 P40_c01.jpg scan_box=616,2028,1106,2098 size=700x100
2026-12-03 08:53:22 UTC  CROP  P41 P41_c01.jpg scan_box=1182,2011,1466,2101 size=700x222
2026-12-03 08:53:22 UTC  CROP  P42 P42_c01.jpg scan_box=1461,1976,1657,2091 size=700x411
2026-12-03 08:53:22 UTC  CROP  P43 P43_c01.jpg scan_box=832,2238,1148,2312 size=700x164
2026-12-03 08:53:22 UTC  CROP  P44 P44_c01.jpg scan_box=11,550,368,850 size=700x588 on=page.jpg
2026-12-03 08:53:22 UTC  CROP  P44 P44_c02.jpg scan_box=3,690,348,970 size=700x568 on=page.jpg
2026-12-03 08:53:23 UTC  CROP  P45 P45_c01.jpg scan_box=0,1121,420,1568 size=658x700 on=page.jpg
2026-12-03 08:53:23 UTC  CROP  P45 P45_c02.jpg scan_box=0,1440,380,1859 size=635x700 on=page.jpg
2026-12-03 08:53:23 UTC  CROP  P46 P46_c01.jpg scan_box=0,1815,412,2186 size=700x630 on=page.jpg
2026-12-03 08:53:23 UTC  CROP  P46 P46_c02.jpg scan_box=0,2002,443,2314 size=700x493 on=page.jpg
2026-12-03 08:54:46 UTC  CROP  P18 P18_c02.jpg scan_box=351,1142,447,1218 size=700x554 on=G02
2026-12-03 08:54:47 UTC  CROP  P43 P43_c02.jpg scan_box=632,2237,813,2334 size=700x375
2026-12-03 08:54:47 UTC  CROP  P45 P45_c03.jpg scan_box=0,1591,376,1931 size=700x633 on=page.jpg
2026-12-03 08:54:47 UTC  CROP  P46 P46_c03.jpg scan_box=223,981,539,1345 size=608x700 on=page.jpg
2026-12-03 08:54:47 UTC  CROP  P46 P46_c04.jpg scan_box=215,837,555,1133 size=700x609 on=page.jpg
2026-12-03 08:56:18 UTC  READINGS  places=43 letters=84 seen_sha256=43666af85011912f6715368c2ea4986d00edf04efbe0b31cb58ebd3e78c52245
2026-12-03 08:57:44 UTC  CROP  P22 P22_c02.jpg scan_box=715,1317,778,1375 size=700x644 on=G03
2026-12-03 08:57:44 UTC  CROP  P28 P28_c02.jpg scan_box=1145,1667,1366,1736 size=700x219 on=G04
2026-12-03 08:57:44 UTC  CROP  P44 P44_c03.jpg scan_box=11,885,180,989 size=700x431 on=page.jpg
2026-12-03 08:58:45 UTC  CROP  P46 P46_c05.jpg scan_box=378,1878,463,1964 size=692x700 on=G04
2026-12-03 09:01:29 UTC  APPLY  places=43 changed=8 page_sha256=cf1c3c7be84fa1daf2df3a5dd045cba7693bc862a720340d280766dd55fc6bfa answers_sha256=a0e420049c3c82bbc092ae39dd45b113833c825d0c8b5d25d95b8a48388f1df2 unknown_commands=0
2026-12-03 09:01:29 UTC  DONE  all conditions hold
```
