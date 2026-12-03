# How the run worked: Q156x9_01_156-9_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_01_156-9_005

Page: cote 156-9, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 09:27:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: X01 (none (G07 x1.00)).

## The log

```
2026-12-03 09:08:46 UTC  PLACES  places=27 pictures=8 his=0 placed_by_map=29
2026-12-03 09:10:03 UTC  CROP  P01 P01_c01.jpg scan_box=790,25,956,106 size=700x342
2026-12-03 09:10:03 UTC  CROP  P03 P03_c01.jpg scan_box=403,262,683,354 size=700x230
2026-12-03 09:10:03 UTC  CROP  P04 P04_c01.jpg scan_box=274,368,408,456 size=700x460
2026-12-03 09:10:03 UTC  CROP  P05 P05_c01.jpg scan_box=572,459,683,528 size=700x435
2026-12-03 09:10:04 UTC  CROP  P06 P06_c01.jpg scan_box=409,530,827,610 size=700x134
2026-12-03 09:10:04 UTC  CROP  P07 P07_c01.jpg scan_box=420,606,618,671 size=700x230
2026-12-03 09:10:04 UTC  CROP  P07 P07_c02.jpg scan_box=414,661,807,745 size=700x150
2026-12-03 09:10:04 UTC  CROP  P08 P08_c01.jpg scan_box=1292,671,1397,725 size=700x360
2026-12-03 09:10:04 UTC  CROP  P13 P13_c01.jpg scan_box=761,936,1229,1008 size=700x108
2026-12-03 09:10:04 UTC  CROP  P14 P14_c01.jpg scan_box=628,1067,1235,1209 size=700x164
2026-12-03 09:10:05 UTC  CROP  P14 P14_c02.jpg scan_box=1246,1026,1674,1219 size=700x316
2026-12-03 09:10:05 UTC  CROP  P15 P15_c01.jpg scan_box=899,1191,1072,1271 size=700x324
2026-12-03 09:10:05 UTC  CROP  P16 P16_c01.jpg scan_box=1178,1189,1431,1268 size=700x219
2026-12-03 09:10:05 UTC  CROP  P18 P18_c01.jpg scan_box=716,1256,991,1327 size=700x181
2026-12-03 09:10:05 UTC  CROP  P19 P19_c01.jpg scan_box=887,1379,1411,1470 size=700x122
2026-12-03 09:10:05 UTC  CROP  P20 P20_c01.jpg scan_box=261,1432,542,1498 size=700x164
2026-12-03 09:10:05 UTC  CROP  P21 P21_c01.jpg scan_box=428,1458,559,1519 size=700x326
2026-12-03 09:10:06 UTC  CROP  P22 P22_c01.jpg scan_box=564,1473,680,1522 size=700x296
2026-12-03 09:10:06 UTC  CROP  P25 P25_c01.jpg scan_box=1348,1488,1643,1541 size=700x126
2026-12-03 09:10:06 UTC  CROP  P26 P26_c01.jpg scan_box=1382,1524,1643,1587 size=700x169
2026-12-03 09:10:06 UTC  CROP  P28 P28_c01.jpg scan_box=1035,1533,1361,1618 size=700x183 on=G05
2026-12-03 09:10:06 UTC  CROP  P29 P29_c01.jpg scan_box=692,1602,1172,1745 size=700x209 on=G05
2026-12-03 09:10:06 UTC  CROP  P29 P29_c02.jpg scan_box=1170,1691,1587,1750 size=700x99 on=G05
2026-12-03 09:10:06 UTC  CROP  P30 P30_c01.jpg scan_box=667,1747,764,1834 size=700x628 on=G06
2026-12-03 09:10:07 UTC  CROP  P31 P31_c01.jpg scan_box=975,1838,1077,1938 size=700x686 on=G06
2026-12-03 09:10:07 UTC  CROP  P32 P32_c01.jpg scan_box=1152,1852,1643,1946 size=700x134 on=G06
2026-12-03 09:10:07 UTC  CROP  P33 P33_c01.jpg scan_box=750,1969,1300,2129 size=700x204 on=G06
2026-12-03 09:10:07 UTC  CROP  P33 P33_c02.jpg scan_box=771,2101,1456,2241 size=700x143 on=G06
2026-12-03 09:12:18 UTC  READINGS  places=27 letters=53 seen_sha256=404e2d72a576a1cf19579dc087b6124c2da7b8504f1433ab4c28bb047ace4a41
2026-12-03 09:13:29 UTC  CROP  P18 P18_c02.jpg scan_box=1055,1249,1308,1314 size=700x180 on=G04
2026-12-03 09:13:29 UTC  CROP  P22 P22_c02.jpg scan_box=487,1466,586,1519 size=700x375 on=G05
2026-12-03 09:13:29 UTC  CROP  P25 P25_c02.jpg scan_box=1385,1507,1640,1567 size=700x165 on=G05
2026-12-03 09:13:30 UTC  CROP  P33 P33_c03.jpg scan_box=1164,2184,1288,2247 size=700x356 on=G06
2026-12-03 09:13:30 UTC  CROP  P34 P34_c01.jpg scan_box=19,416,259,733 size=530x700 on=G02
2026-12-03 09:13:30 UTC  CROP  P35 P35_c01.jpg scan_box=19,842,540,1417 size=634x700 on=page.jpg
2026-12-03 09:13:30 UTC  CROP  P35 P35_c02.jpg scan_box=439,642,871,998 size=700x577 on=page.jpg
2026-12-03 09:13:30 UTC  CROP  P36 P36_c01.jpg scan_box=25,1621,314,1770 size=700x361 on=G05
2026-12-03 09:16:49 UTC  APPLY  places=27 changed=15 page_sha256=3793173559b473dd3c33b2bb34d2d002ffeafb360061a7bdcf79f7c467cbd6c5 answers_sha256=fca186724427bf0c1d19d5c10524ee09f4f2125f8f9a54f72047e049ba2d7270 unknown_commands=1
2026-12-03 09:16:50 UTC  DONE  all conditions hold
2026-12-03 09:17:10 UTC  APPLY  places=27 changed=15 page_sha256=ea86a63a480ba84b8669d473d833e352b56d2e77e5262975e26e3e336ed06282 answers_sha256=ee6c056b39c7dc207c3a41df126b1cdbcf9987f3d876a62fd4ccd6e8852d85f4 unknown_commands=0
2026-12-03 09:17:10 UTC  DONE  all conditions hold
2026-12-03 09:27:13 UTC  DONE  all conditions hold
```
