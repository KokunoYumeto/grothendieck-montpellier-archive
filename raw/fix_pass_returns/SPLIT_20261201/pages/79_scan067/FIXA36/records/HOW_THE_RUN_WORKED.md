# How the run worked: FIXA36_79_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA36_79_067

Page: cote 79, scan 67. Written by tools/done.py from out/progress.log, 2026-12-01 15:40:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:16:45 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=19
2026-12-01 15:17:07 UTC  CROP  P01 P01_c01.jpg scan_box=536,157,627,255 size=650x700
2026-12-01 15:17:07 UTC  CROP  P02 P02_c01.jpg scan_box=611,176,854,269 size=700x268
2026-12-01 15:17:07 UTC  CROP  P03 P03_c01.jpg scan_box=1363,172,1450,251 size=700x636
2026-12-01 15:17:07 UTC  CROP  P04 P04_c01.jpg scan_box=1481,184,1575,248 size=700x477
2026-12-01 15:17:07 UTC  CROP  P05 P05_c01.jpg scan_box=626,268,1073,399 size=700x205
2026-12-01 15:17:07 UTC  CROP  P05 P05_c02.jpg scan_box=1178,283,1565,388 size=700x190
2026-12-01 15:17:07 UTC  CROP  P06 P06_c01.jpg scan_box=1263,416,1521,506 size=700x244
2026-12-01 15:17:07 UTC  CROP  P09 P09_c01.jpg scan_box=684,699,783,781 size=700x580
2026-12-01 15:17:07 UTC  CROP  P10 P10_c01.jpg scan_box=1489,652,1611,740 size=700x505
2026-12-01 15:17:08 UTC  CROP  P11 P11_c01.jpg scan_box=1035,855,1236,940 size=700x296
2026-12-01 15:17:08 UTC  CROP  P12 P12_c01.jpg scan_box=1331,943,1417,1024 size=700x659
2026-12-01 15:17:08 UTC  CROP  P13 P13_c01.jpg scan_box=519,1080,960,1268 size=700x298
2026-12-01 15:17:08 UTC  CROP  P13 P13_c02.jpg scan_box=1010,1050,1516,1214 size=700x227
2026-12-01 15:17:08 UTC  CROP  P14 P14_c01.jpg scan_box=577,1264,1261,1394 size=700x133
2026-12-01 15:17:08 UTC  CROP  P15 P15_c01.jpg scan_box=513,1406,1045,1556 size=700x197
2026-12-01 15:17:08 UTC  CROP  P15 P15_c02.jpg scan_box=1073,1370,1558,1492 size=700x176
2026-12-01 15:17:08 UTC  CROP  P16 P16_c01.jpg scan_box=399,1537,517,1651 size=700x676
2026-12-01 15:17:08 UTC  CROP  P17 P17_c01.jpg scan_box=1220,1463,1635,1560 size=700x164
2026-12-01 15:17:08 UTC  CROP  P18 P18_c01.jpg scan_box=535,1622,1062,1738 size=700x154
2026-12-01 15:17:08 UTC  CROP  P18 P18_c02.jpg scan_box=1093,1561,1661,1684 size=700x152
2026-12-01 15:17:08 UTC  CROP  P19 P19_c01.jpg scan_box=734,1740,1108,1846 size=700x198
2026-12-01 15:17:08 UTC  CROP  P21 P21_c01.jpg scan_box=1200,1827,1579,1914 size=700x161
2026-12-01 15:17:08 UTC  CROP  P24 P24_c01.jpg scan_box=467,2229,716,2325 size=700x270
2026-12-01 15:17:08 UTC  CROP  P26 P26_c01.jpg scan_box=32,1229,249,1403 size=700x561
2026-12-01 15:17:08 UTC  CROP  P26 P26_c02.jpg scan_box=229,1178,530,1368 size=700x442
2026-12-01 15:17:08 UTC  CROP  P26 P26_c03.jpg scan_box=31,1394,523,1626 size=700x330
2026-12-01 15:17:08 UTC  CROP  P26 P26_c04.jpg scan_box=283,1323,572,1511 size=700x455
2026-12-01 15:17:41 UTC  READINGS  places=20 letters=33 seen_sha256=759401176ceea5b0c0a6ec50f79f1a46ac25bc99bfdf4a3742316075e05496ca
2026-12-01 15:18:09 UTC  CROP  P14 P14_c02.jpg scan_box=815,1187,1224,1384 size=700x337 on=G02
2026-12-01 15:18:09 UTC  CROP  P15 P15_c03.jpg scan_box=1308,1380,1398,1503 size=512x700 on=G02
2026-12-01 15:18:09 UTC  CROP  P17 P17_c02.jpg scan_box=1215,1447,1672,1585 size=700x211 on=G03
2026-12-01 15:18:09 UTC  CROP  P18 P18_c03.jpg scan_box=285,1680,421,1781 size=700x520 on=G03
2026-12-01 15:18:10 UTC  CROP  P26 P26_c05.jpg scan_box=243,1187,552,1305 size=700x267 on=M01
2026-12-01 15:18:10 UTC  CROP  P26 P26_c06.jpg scan_box=248,1293,552,1431 size=700x318 on=M01
2026-12-01 15:18:10 UTC  CROP  P26 P26_c07.jpg scan_box=218,1359,540,1521 size=700x352 on=M01
2026-12-01 15:19:04 UTC  APPLY  places=20 changed=8 page_sha256=611651de1a9a648bd87f27d076e8555bbdcb29d4485751844c5f46d5ca272276 answers_sha256=4d5ea3a0c2b012638054419a1d4d180d9dcdfe2c8b2172f6db196b59b4f9d66e unknown_commands=0
2026-12-01 15:19:05 UTC  DONE  all conditions hold
2026-12-01 15:40:21 UTC  DONE  all conditions hold
```
