# How the run worked: Q156x7_01_156-7_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_01_156-7_010

Page: cote 156-7, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 08:46:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 14 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 6 |
| PAGE | 11 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 32 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:34 UTC  PLACES  places=39 pictures=6 his=5 placed_by_map=52
2026-12-03 08:38:25 UTC  CROP  P01 P01_c01.jpg scan_box=242,200,838,286 size=700x101
2026-12-03 08:38:25 UTC  CROP  P02 P02_c01.jpg scan_box=497,275,571,350 size=691x700
2026-12-03 08:38:26 UTC  CROP  P03 P03_c01.jpg scan_box=651,271,902,346 size=700x209
2026-12-03 08:38:26 UTC  CROP  P08 P08_c01.jpg scan_box=771,544,1031,611 size=700x180
2026-12-03 08:38:26 UTC  CROP  P10 P10_c01.jpg scan_box=601,622,1195,707 size=700x100
2026-12-03 08:38:26 UTC  CROP  P11 P11_c01.jpg scan_box=487,725,569,816 size=631x700
2026-12-03 08:38:26 UTC  CROP  P12 P12_c01.jpg scan_box=798,721,1184,793 size=700x131
2026-12-03 08:38:26 UTC  CROP  P13 P13_c01.jpg scan_box=1384,720,1525,786 size=700x328
2026-12-03 08:38:26 UTC  CROP  P14 P14_c01.jpg scan_box=1518,714,1659,786 size=700x357
2026-12-03 08:38:27 UTC  CROP  P15 P15_c01.jpg scan_box=577,820,700,880 size=700x341
2026-12-03 08:38:27 UTC  CROP  P16 P16_c01.jpg scan_box=1267,785,1493,872 size=700x269
2026-12-03 08:38:27 UTC  CROP  P17 P17_c01.jpg scan_box=306,901,651,976 size=700x152
2026-12-03 08:38:27 UTC  CROP  P18 P18_c01.jpg scan_box=695,881,904,948 size=700x224
2026-12-03 08:38:27 UTC  CROP  P19 P19_c01.jpg scan_box=912,872,1092,943 size=700x276
2026-12-03 08:38:27 UTC  CROP  P20 P20_c01.jpg scan_box=1113,860,1298,936 size=700x288
2026-12-03 08:38:27 UTC  CROP  P21 P21_c01.jpg scan_box=1309,860,1468,929 size=700x304
2026-12-03 08:38:28 UTC  CROP  P22 P22_c01.jpg scan_box=461,965,637,1044 size=700x314
2026-12-03 08:38:28 UTC  CROP  P23 P23_c01.jpg scan_box=941,929,1157,1010 size=700x262
2026-12-03 08:38:28 UTC  CROP  P24 P24_c01.jpg scan_box=1203,895,1658,1012 size=700x180
2026-12-03 08:38:28 UTC  CROP  P26 P26_c01.jpg scan_box=693,1110,1076,1210 size=700x183
2026-12-03 08:38:56 UTC  CROP  P28 P28_c01.jpg scan_box=313,1228,630,1321 size=700x205
2026-12-03 08:38:56 UTC  CROP  P29 P29_c01.jpg scan_box=675,1215,898,1304 size=700x279
2026-12-03 08:38:56 UTC  CROP  P31 P31_c01.jpg scan_box=889,1296,1169,1400 size=700x260
2026-12-03 08:38:56 UTC  CROP  P33 P33_c01.jpg scan_box=577,1374,717,1451 size=700x385
2026-12-03 08:38:56 UTC  CROP  P36 P36_c01.jpg scan_box=430,1566,600,1671 size=700x432
2026-12-03 08:38:56 UTC  CROP  P37 P37_c01.jpg scan_box=1012,1556,1198,1667 size=700x418
2026-12-03 08:38:57 UTC  CROP  P38 P38_c01.jpg scan_box=472,1614,915,1721 size=700x169
2026-12-03 08:38:57 UTC  CROP  P39 P39_c01.jpg scan_box=590,1736,1435,1837 size=700x84
2026-12-03 08:38:57 UTC  CROP  P42 P42_c01.jpg scan_box=590,1910,708,1966 size=700x332
2026-12-03 08:38:57 UTC  CROP  P43 P43_c01.jpg scan_box=747,1930,995,2094 size=700x463
2026-12-03 08:38:57 UTC  CROP  P44 P44_c01.jpg scan_box=1101,1937,1168,2005 size=690x700
2026-12-03 08:38:57 UTC  CROP  P47 P47_c01.jpg scan_box=1390,1954,1664,2096 size=700x363
2026-12-03 08:38:58 UTC  CROP  P50 P50_c01.jpg scan_box=1014,2120,1109,2173 size=700x391
2026-12-03 08:38:58 UTC  CROP  P53 P53_c01.jpg scan_box=23,751,307,1108 size=557x700 on=G02
2026-12-03 08:38:58 UTC  CROP  P54 P54_c01.jpg scan_box=22,1285,318,1579 size=700x695
2026-12-03 08:38:58 UTC  CROP  P55 P55_c01.jpg scan_box=11,1555,331,2013 size=489x700
2026-12-03 08:42:13 UTC  READINGS  places=39 letters=67 seen_sha256=8f938bd60fa897224e3321bccb04c19d2b3ea3ca262087b4e032560c44284c3f
2026-12-03 08:43:47 UTC  CROP  P09 P09_c01.jpg scan_box=1261,480,1645,604 size=700x226
2026-12-03 08:43:47 UTC  CROP  P53 P53_c02.jpg scan_box=24,1285,318,1579 size=700x700 on=M01
2026-12-03 08:43:47 UTC  CROP  P54 P54_c02.jpg scan_box=17,748,321,1110 size=588x700 on=G02
2026-12-03 08:43:47 UTC  CROP  P55 P55_c02.jpg scan_box=128,1329,315,1437 size=700x404 on=M01
2026-12-03 08:46:04 UTC  APPLY  places=39 changed=21 page_sha256=4e8bb136dbf192bc0b9a9d0ddc9e5db2c2f311408465d46db213d2d1e3ef3bbf answers_sha256=d2506686e19687c6a4ea38b92b223bbaad5bfeb3fafc4a0458ae926560ae6f99 unknown_commands=0
2026-12-03 08:46:04 UTC  DONE  all conditions hold
```
