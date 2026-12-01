# How the run worked: FIXB01_70_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_007

Page: cote 70, scan 7. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:07:19 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=0
2026-12-01 11:07:42 UTC  CROP  P01 P01_c01.jpg scan_box=768,70,862,126 size=700x417
2026-12-01 11:07:43 UTC  CROP  P02 P02_c01.jpg scan_box=527,234,620,334 size=651x700 on=G02
2026-12-01 11:07:43 UTC  CROP  P02 P02_c02.jpg scan_box=931,216,1216,320 size=700x255 on=G02
2026-12-01 11:07:44 UTC  CROP  P02 P02_c03.jpg scan_box=1231,206,1543,311 size=700x236 on=G02
2026-12-01 11:07:44 UTC  CROP  P03 P03_c01.jpg scan_box=267,336,844,396 size=700x73
2026-12-01 11:07:45 UTC  CROP  P04 P04_c01.jpg scan_box=288,386,1261,461 size=700x54
2026-12-01 11:07:45 UTC  CROP  P05 P05_c01.jpg scan_box=528,444,1120,548 size=700x123
2026-12-01 11:07:46 UTC  CROP  P06 P06_c01.jpg scan_box=818,583,911,659 size=700x572 on=G03
2026-12-01 11:07:59 UTC  CROP  P07 P07_c01.jpg scan_box=789,703,1032,783 size=700x230 on=G03
2026-12-01 11:08:00 UTC  CROP  P08 P08_c01.jpg scan_box=1380,926,1467,1011 size=700x684
2026-12-01 11:08:00 UTC  CROP  P09 P09_c01.jpg scan_box=1487,872,1654,972 size=700x419
2026-12-01 11:08:01 UTC  CROP  P10 P10_c01.jpg scan_box=417,1062,692,1137 size=700x191 on=G04
2026-12-01 11:08:01 UTC  CROP  P11 P11_c01.jpg scan_box=839,1031,1638,1106 size=700x66 on=G04
2026-12-01 11:08:01 UTC  CROP  P11 P11_c02.jpg scan_box=974,1106,1417,1184 size=700x123 on=G04
2026-12-01 11:08:02 UTC  CROP  P12 P12_c01.jpg scan_box=759,1139,1248,1201 size=700x89
2026-12-01 11:08:02 UTC  CROP  P13 P13_c01.jpg scan_box=995,1281,1494,1376 size=700x133
2026-12-01 11:08:03 UTC  CROP  P13 P13_c02.jpg scan_box=1475,1259,1659,1333 size=700x282
2026-12-01 11:08:04 UTC  CROP  P14 P14_c01.jpg scan_box=263,1506,401,1649 size=676x700
2026-12-01 11:08:04 UTC  CROP  P15 P15_c01.jpg scan_box=495,1461,1257,1570 size=700x100
2026-12-01 11:08:15 UTC  CROP  P11 P11_c03.jpg scan_box=11,1095,706,1265 size=700x171 on=G04
2026-12-01 11:08:16 UTC  CROP  P11 P11_c04.jpg scan_box=646,1093,1163,1172 size=700x107 on=G04
2026-12-01 11:08:16 UTC  CROP  P11 P11_c05.jpg scan_box=1134,1066,1660,1157 size=700x121 on=G04
2026-12-01 11:08:17 UTC  CROP  P11 P11_c06.jpg scan_box=1106,1132,1660,1201 size=700x87 on=G04
2026-12-01 11:08:17 UTC  CROP  P12 P12_c02.jpg scan_box=251,1177,1193,1244 size=700x50 on=G04
2026-12-01 11:08:18 UTC  CROP  P16 P16_c01.jpg scan_box=440,1698,521,1854 size=363x700
2026-12-01 11:08:18 UTC  CROP  P17 P17_c01.jpg scan_box=769,1719,839,1810 size=538x700
2026-12-01 11:08:19 UTC  CROP  P18 P18_c01.jpg scan_box=880,1697,1098,1760 size=700x202
2026-12-01 11:08:19 UTC  CROP  P19 P19_c01.jpg scan_box=1123,1663,1213,1792 size=488x700
2026-12-01 11:08:20 UTC  CROP  P20 P20_c01.jpg scan_box=686,1806,822,1896 size=700x463
2026-12-01 11:08:35 UTC  CROP  P20 P20_c02.jpg scan_box=889,1780,1212,1890 size=700x238
2026-12-01 11:08:35 UTC  CROP  P21 P21_c01.jpg scan_box=1194,1826,1620,2012 size=700x306
2026-12-01 11:08:36 UTC  CROP  P22 P22_c01.jpg scan_box=37,22,261,154 size=700x412 on=G01
2026-12-01 11:08:36 UTC  CROP  P23 P23_c01.jpg scan_box=1,1161,383,1444 size=700x519 on=G04
2026-12-01 11:08:37 UTC  CROP  P11 P11_c07.jpg scan_box=34,1196,289,1307 size=700x305 on=G04
2026-12-01 11:08:37 UTC  CROP  P11 P11_c08.jpg scan_box=1254,1108,1648,1212 size=700x185 on=G04
2026-12-01 11:08:38 UTC  CROP  P12 P12_c03.jpg scan_box=652,1163,1646,1232 size=700x49 on=G04
2026-12-01 11:08:38 UTC  CROP  P02 P02_c04.jpg scan_box=1263,304,1663,383 size=700x138 on=G02
2026-12-01 11:08:58 UTC  CROP  P11 P11_c09.jpg scan_box=51,1093,1671,1432 size=700x146 on=page.jpg
2026-12-01 11:08:58 UTC  CROP  P12 P12_c04.jpg scan_box=546,1184,1667,1321 size=700x86 on=page.jpg
2026-12-01 11:08:59 UTC  CROP  P13 P13_c03.jpg scan_box=677,1284,1675,1504 size=700x154 on=page.jpg
2026-12-01 11:08:59 UTC  CROP  P10 P10_c02.jpg scan_box=413,1065,681,1139 size=700x193 on=G04
2026-12-01 11:09:00 UTC  CROP  P04 P04_c02.jpg scan_box=427,391,828,469 size=700x136 on=G02
2026-12-01 11:09:00 UTC  CROP  P21 P21_c02.jpg scan_box=1015,1787,1109,1857 size=700x521 on=G05
2026-12-01 11:09:49 UTC  READINGS  places=23 letters=41 seen_sha256=946c724d4d77b6b7743f38df20b1b9ed934f63c35df890c17e0f2d401d905d0e
2026-12-01 11:10:14 UTC  CROP  P11 P11_c10.jpg scan_box=965,1095,1309,1146 size=700x104 on=G04
2026-12-01 11:10:14 UTC  CROP  P11 P11_c11.jpg scan_box=53,1160,457,1245 size=700x147 on=G04
2026-12-01 11:10:15 UTC  CROP  P11 P11_c12.jpg scan_box=30,1238,294,1418 size=700x477 on=G04
2026-12-01 11:10:15 UTC  CROP  P12 P12_c05.jpg scan_box=1192,1152,1514,1195 size=700x93 on=G04
2026-12-01 11:10:16 UTC  CROP  P13 P13_c04.jpg scan_box=1514,1262,1573,1322 size=688x700 on=G04
2026-12-01 11:10:16 UTC  CROP  P19 P19_c02.jpg scan_box=1135,1692,1209,1791 size=523x700 on=G05
2026-12-01 11:10:17 UTC  CROP  P21 P21_c03.jpg scan_box=1194,1784,1564,1877 size=700x176 on=G05
2026-12-01 11:10:17 UTC  CROP  P09 P09_c02.jpg scan_box=1484,893,1658,974 size=700x326 on=G04
2026-12-01 11:10:59 UTC  APPLY  places=23 changed=11 page_sha256=b265a72ff4e5f09322d91b316e8d90007bb2d120ddc9a3903684119bbe39e8ca answers_sha256=a79ad7d8addf3ae54cf3acbaf89eac656e54808f6b9ddfc73d3c861435bfd491 unknown_commands=0
2026-12-01 11:11:15 UTC  DONE  all conditions hold
2026-12-01 11:36:38 UTC  DONE  all conditions hold
```
