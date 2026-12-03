# How the run worked: Q29_16_29_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_16_29_101

Page: cote 29, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 20:55:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 13 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 32 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:46:18 UTC  PLACES  places=38 pictures=3 his=3 placed_by_map=39
2026-12-03 20:46:36 UTC  CROP  P03 P03_c01.jpg scan_box=231,339,576,466 size=700x258
2026-12-03 20:46:36 UTC  CROP  P04 P04_c01.jpg scan_box=653,346,1033,440 size=700x173
2026-12-03 20:46:37 UTC  CROP  P05 P05_c01.jpg scan_box=269,525,699,633 size=700x176
2026-12-03 20:46:37 UTC  CROP  P06 P06_c01.jpg scan_box=1434,519,1596,600 size=700x350
2026-12-03 20:46:37 UTC  CROP  P07 P07_c01.jpg scan_box=519,615,669,743 size=700x597 on=G02
2026-12-03 20:46:37 UTC  CROP  P08 P08_c01.jpg scan_box=1064,588,1222,718 size=700x576 on=G02
2026-12-03 20:46:37 UTC  CROP  P09 P09_c01.jpg scan_box=715,706,907,809 size=700x376 on=G02
2026-12-03 20:46:37 UTC  CROP  P11 P11_c01.jpg scan_box=1254,687,1548,776 size=700x212 on=G02
2026-12-03 20:46:37 UTC  CROP  P12 P12_c01.jpg scan_box=452,818,631,927 size=700x426
2026-12-03 20:46:37 UTC  CROP  P13 P13_c01.jpg scan_box=729,795,1188,912 size=700x178
2026-12-03 20:46:37 UTC  CROP  P14 P14_c01.jpg scan_box=1194,740,1471,912 size=700x435
2026-12-03 20:46:37 UTC  CROP  P15 P15_c01.jpg scan_box=1324,774,1620,895 size=700x286
2026-12-03 20:46:37 UTC  CROP  P16 P16_c01.jpg scan_box=271,913,518,1017 size=700x295
2026-12-03 20:46:38 UTC  CROP  P17 P17_c01.jpg scan_box=492,885,636,992 size=700x520
2026-12-03 20:46:38 UTC  CROP  P18 P18_c01.jpg scan_box=599,881,879,1002 size=700x302
2026-12-03 20:46:38 UTC  CROP  P19 P19_c01.jpg scan_box=1196,854,1569,979 size=700x235
2026-12-03 20:46:38 UTC  CROP  P20 P20_c01.jpg scan_box=611,963,1173,1074 size=700x138
2026-12-03 20:46:38 UTC  CROP  P21 P21_c01.jpg scan_box=1299,938,1471,1049 size=700x452
2026-12-03 20:46:38 UTC  CROP  P22 P22_c01.jpg scan_box=1219,1005,1651,1158 size=700x248
2026-12-03 20:48:08 UTC  CROP  P23 P23_c01.jpg scan_box=282,1148,854,1279 size=700x160
2026-12-03 20:48:09 UTC  CROP  P23 P23_c02.jpg scan_box=714,1142,1167,1282 size=700x216
2026-12-03 20:48:09 UTC  CROP  P24 P24_c01.jpg scan_box=1335,1131,1622,1238 size=700x261
2026-12-03 20:48:09 UTC  CROP  P25 P25_c01.jpg scan_box=428,1253,1015,1359 size=700x126
2026-12-03 20:48:09 UTC  CROP  P26 P26_c01.jpg scan_box=972,1240,1244,1324 size=700x216
2026-12-03 20:48:09 UTC  CROP  P27 P27_c01.jpg scan_box=278,1274,422,1422 size=681x700
2026-12-03 20:48:09 UTC  CROP  P28 P28_c01.jpg scan_box=349,1290,936,1403 size=700x135
2026-12-03 20:48:09 UTC  CROP  P29 P29_c01.jpg scan_box=888,1274,1385,1397 size=700x173
2026-12-03 20:48:09 UTC  CROP  P31 P31_c01.jpg scan_box=464,1370,694,1508 size=700x420
2026-12-03 20:48:09 UTC  CROP  P32 P32_c01.jpg scan_box=275,1473,885,1586 size=700x130
2026-12-03 20:48:09 UTC  CROP  P32 P32_c02.jpg scan_box=701,1448,1276,1599 size=700x184
2026-12-03 20:48:09 UTC  CROP  P33 P33_c01.jpg scan_box=1127,1452,1559,1639 size=700x303
2026-12-03 20:48:09 UTC  CROP  P34 P34_c01.jpg scan_box=496,1622,1167,1750 size=700x134
2026-12-03 20:48:10 UTC  CROP  P34 P34_c02.jpg scan_box=1220,1591,1649,1722 size=700x214
2026-12-03 20:48:10 UTC  CROP  P34 P34_c03.jpg scan_box=888,1706,1402,1844 size=700x188
2026-12-03 20:48:20 UTC  CROP  P35 P35_c01.jpg scan_box=729,1809,984,1895 size=700x236
2026-12-03 20:48:20 UTC  CROP  P36 P36_c01.jpg scan_box=624,1860,1041,1977 size=700x196
2026-12-03 20:48:20 UTC  CROP  P36 P36_c02.jpg scan_box=1071,1811,1657,1930 size=700x142
2026-12-03 20:48:20 UTC  CROP  P36 P36_c03.jpg scan_box=1119,1883,1488,2050 size=700x317
2026-12-03 20:48:21 UTC  CROP  P37 P37_c01.jpg scan_box=385,2028,860,2140 size=700x165
2026-12-03 20:48:21 UTC  CROP  P38 P38_c01.jpg scan_box=821,2030,1265,2134 size=700x164
2026-12-03 20:48:21 UTC  CROP  P39 P39_c01.jpg scan_box=1224,2023,1620,2138 size=700x203
2026-12-03 20:48:21 UTC  CROP  P40 P40_c01.jpg scan_box=1119,150,1322,275 size=700x431 on=G01
2026-12-03 20:48:21 UTC  CROP  P41 P41_c01.jpg scan_box=43,810,269,1479 size=236x700 on=G03
2026-12-03 20:48:53 UTC  READINGS  places=38 letters=72 seen_sha256=e2395ac94bfc9ba165983764ccb420fea484207b51c9def7044ec29222486a81
2026-12-03 20:50:18 UTC  APPLY-STOPPED  rows P36 and P41 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:50:22 UTC  APPLY-STOPPED  rows P36 and P41 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:50:32 UTC  APPLY  places=38 changed=6 page_sha256=bd8b709d709e0d255f8c8e2d4184553fa6fa7cd1c170d3168cd33b86256efd50 answers_sha256=a092fd5c030378ced8569e7d885eceee6708559439694d658078d474756be938 unknown_commands=0
2026-12-03 20:50:32 UTC  DONE  all conditions hold
2026-12-03 20:55:56 UTC  DONE  all conditions hold
```
