# How the run worked: Q161x2_05_161-2_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_05_161-2_051

Page: cote 161-2, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 55 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 57 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

55 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 19 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 14 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 41 |
| low | 5 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 32 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:47 UTC  PLACES  places=55 pictures=7 his=0 placed_by_map=66
2026-12-02 08:22:19 UTC  CROP  P01 P01_c01.jpg scan_box=214,48,299,122 size=700x609
2026-12-02 08:22:19 UTC  CROP  P02 P02_c01.jpg scan_box=343,50,588,146 size=700x274
2026-12-02 08:22:19 UTC  CROP  P03 P03_c01.jpg scan_box=696,47,1142,118 size=700x111
2026-12-02 08:22:19 UTC  CROP  P04 P04_c01.jpg scan_box=603,120,807,185 size=700x223
2026-12-02 08:22:20 UTC  CROP  P05 P05_c01.jpg scan_box=1192,109,1348,183 size=700x332
2026-12-02 08:22:20 UTC  CROP  P07 P07_c01.jpg scan_box=364,266,531,327 size=700x256
2026-12-02 08:22:20 UTC  CROP  P09 P09_c01.jpg scan_box=1076,370,1326,437 size=700x188
2026-12-02 08:22:20 UTC  CROP  P10 P10_c01.jpg scan_box=464,442,615,498 size=700x260
2026-12-02 08:22:20 UTC  CROP  P11 P11_c01.jpg scan_box=800,443,926,498 size=700x306
2026-12-02 08:22:20 UTC  CROP  P12 P12_c01.jpg scan_box=508,495,875,552 size=700x109 on=G03
2026-12-02 08:22:21 UTC  CROP  P13 P13_c01.jpg scan_box=990,488,1176,547 size=700x222 on=G02
2026-12-02 08:22:21 UTC  CROP  P14 P14_c01.jpg scan_box=225,575,300,622 size=700x439
2026-12-02 08:22:21 UTC  CROP  P15 P15_c01.jpg scan_box=737,570,975,625 size=700x162
2026-12-02 08:22:21 UTC  CROP  P16 P16_c01.jpg scan_box=740,605,1086,661 size=700x113
2026-12-02 08:22:21 UTC  CROP  P17 P17_c01.jpg scan_box=399,651,677,697 size=700x116
2026-12-02 08:22:21 UTC  CROP  P19 P19_c01.jpg scan_box=384,691,740,740 size=700x96
2026-12-02 08:22:22 UTC  CROP  P21 P21_c01.jpg scan_box=898,646,1015,696 size=700x299
2026-12-02 08:22:22 UTC  CROP  P22 P22_c01.jpg scan_box=1160,680,1341,741 size=700x236
2026-12-02 08:22:22 UTC  CROP  P23 P23_c01.jpg scan_box=228,734,304,781 size=700x433
2026-12-02 08:22:22 UTC  CROP  P24 P24_c01.jpg scan_box=600,727,735,783 size=700x290
2026-12-02 08:22:22 UTC  CROP  P25 P25_c01.jpg scan_box=753,727,849,779 size=700x379
2026-12-02 08:22:23 UTC  CROP  P27 P27_c01.jpg scan_box=1011,716,1246,784 size=700x203
2026-12-02 08:22:23 UTC  CROP  P29 P29_c01.jpg scan_box=887,807,1097,857 size=700x167 on=G04
2026-12-02 08:22:23 UTC  CROP  P30 P30_c01.jpg scan_box=1084,795,1352,857 size=700x162
2026-12-02 08:22:23 UTC  CROP  P31 P31_c01.jpg scan_box=224,848,320,901 size=700x386
2026-12-02 08:22:23 UTC  CROP  P32 P32_c01.jpg scan_box=1013,825,1108,888 size=700x464
2026-12-02 08:22:23 UTC  CROP  P33 P33_c01.jpg scan_box=1073,821,1145,879 size=700x564
2026-12-02 08:22:23 UTC  CROP  P34 P34_c01.jpg scan_box=383,874,612,930 size=700x171
2026-12-02 08:22:24 UTC  CROP  P35 P35_c01.jpg scan_box=852,852,973,914 size=700x359
2026-12-02 08:22:24 UTC  CROP  P36 P36_c01.jpg scan_box=953,862,1094,930 size=700x338
2026-12-02 08:22:55 UTC  CROP  P37 P37_c01.jpg scan_box=1225,886,1353,932 size=700x252
2026-12-02 08:22:55 UTC  CROP  P38 P38_c01.jpg scan_box=486,906,663,965 size=700x233
2026-12-02 08:22:55 UTC  CROP  P39 P39_c01.jpg scan_box=887,967,1025,1022 size=700x279
2026-12-02 08:22:55 UTC  CROP  P40 P40_c01.jpg scan_box=1207,948,1354,1012 size=700x305
2026-12-02 08:22:56 UTC  CROP  P41 P41_c01.jpg scan_box=502,1067,627,1129 size=700x347
2026-12-02 08:22:56 UTC  CROP  P42 P42_c01.jpg scan_box=950,1085,1043,1145 size=700x452
2026-12-02 08:22:56 UTC  CROP  P43 P43_c01.jpg scan_box=733,1140,1040,1202 size=700x141
2026-12-02 08:22:56 UTC  CROP  P44 P44_c01.jpg scan_box=532,1218,659,1264 size=700x254
2026-12-02 08:22:56 UTC  CROP  P45 P45_c01.jpg scan_box=445,1265,577,1346 size=700x430
2026-12-02 08:22:56 UTC  CROP  P46 P46_c01.jpg scan_box=909,1252,979,1336 size=583x700
2026-12-02 08:22:56 UTC  CROP  P47 P47_c01.jpg scan_box=536,1336,802,1414 size=700x205
2026-12-02 08:22:57 UTC  CROP  P48 P48_c01.jpg scan_box=877,1329,1143,1397 size=700x179
2026-12-02 08:22:57 UTC  CROP  P49 P49_c01.jpg scan_box=1137,1312,1349,1390 size=700x258
2026-12-02 08:22:57 UTC  CROP  P53 P53_c01.jpg scan_box=716,1462,820,1523 size=700x411
2026-12-02 08:22:57 UTC  CROP  P54 P54_c01.jpg scan_box=1033,1462,1089,1520 size=676x700
2026-12-02 08:22:57 UTC  CROP  P56 P56_c01.jpg scan_box=651,1589,802,1643 size=700x250
2026-12-02 08:22:57 UTC  CROP  P57 P57_c01.jpg scan_box=465,1641,536,1699 size=700x572
2026-12-02 08:22:58 UTC  CROP  P59 P59_c01.jpg scan_box=1082,1632,1248,1700 size=700x287
2026-12-02 08:22:58 UTC  CROP  P60 P60_c01.jpg scan_box=285,1682,389,1736 size=700x363
2026-12-02 08:22:58 UTC  CROP  P62 P62_c01.jpg scan_box=733,1666,791,1729 size=644x700
2026-12-02 08:22:58 UTC  CROP  P63 P63_c01.jpg scan_box=769,1672,1107,1731 size=700x122
2026-12-02 08:22:58 UTC  CROP  P64 P64_c01.jpg scan_box=1181,1656,1262,1729 size=700x631
2026-12-02 08:22:58 UTC  CROP  P65 P65_c01.jpg scan_box=284,1722,425,1754 size=700x159
2026-12-02 08:22:59 UTC  CROP  P66 P66_c01.jpg scan_box=641,1720,795,1755 size=700x159
2026-12-02 08:22:59 UTC  CROP  P67 P67_c01.jpg scan_box=43,554,234,695 size=700x517 on=page.jpg
2026-12-02 08:22:59 UTC  CROP  P34 P34_c02.jpg scan_box=517,880,628,926 size=700x290 on=G04
2026-12-02 08:22:59 UTC  CROP  P21 P21_c02.jpg scan_box=905,686,1167,740 size=700x144 on=G03
2026-12-02 08:24:32 UTC  READINGS  places=55 letters=110 seen_sha256=3a7bd8a0438b74240f274cbc042d61971f25adc174227ad344260548d1bd6a13
2026-12-02 08:25:58 UTC  CROP  X01 X01_c01.jpg scan_box=344,1151,415,1213 size=700x611 on=G05
2026-12-02 08:25:58 UTC  CROP  P58 P58_c01.jpg scan_box=805,1629,1074,1692 size=700x164 on=G06
2026-12-02 08:25:58 UTC  CROP  P61 P61_c01.jpg scan_box=577,1679,689,1743 size=700x400 on=G07
2026-12-02 08:26:34 UTC  CROP  X02 X02_c01.jpg scan_box=583,1681,682,1750 size=700x488 on=G07
2026-12-02 08:26:34 UTC  CROP  X03 X03_c01.jpg scan_box=429,1720,645,1753 size=700x107 on=G07
2026-12-02 08:28:29 UTC  APPLY  places=55 changed=25 page_sha256=0bae823b156fa149f1ea1009c44802aa0d2c6ccbbe159444e70b6917cf0cc663 answers_sha256=0d4be649033149de9b2dc7bb473e5c9301e2f2aa1e1b9a41e311dbff50d13b78 unknown_commands=0
2026-12-02 08:28:29 UTC  DONE  all conditions hold
2026-12-02 08:42:49 UTC  APPLY  places=55 changed=25 page_sha256=0bae823b156fa149f1ea1009c44802aa0d2c6ccbbe159444e70b6917cf0cc663 answers_sha256=3d3ff8bc888894032f09821c8f366f98bc80ce00da5816e4abf4d01da8a91f86 unknown_commands=0
2026-12-02 08:42:49 UTC  DONE  all conditions hold
2026-12-02 08:49:37 UTC  DONE  all conditions hold
```
