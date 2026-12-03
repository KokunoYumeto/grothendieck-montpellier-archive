# How the run worked: Q46_01_46_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_01_46_057

Page: cote 46, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 12:25:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 12 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 26 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 7 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: P04 (none (G01 x0.93)), P16 (none (G01 x0.93)), P19 (none (G02 x0.85)), P24 (none (G02 x0.85)), P40 (none (G04 x0.70)), P43 (none (G04 x0.70)), P45 (none (G04 x0.70)).

## The log

```
2026-12-03 12:10:50 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=49
2026-12-03 12:12:57 UTC  CROP  P02 P02_c01.jpg scan_box=747,71,861,134 size=700x387
2026-12-03 12:12:57 UTC  CROP  P03 P03_c01.jpg scan_box=863,67,1015,138 size=700x327
2026-12-03 12:12:57 UTC  CROP  P05 P05_c01.jpg scan_box=808,154,920,220 size=700x412
2026-12-03 12:12:57 UTC  CROP  P06 P06_c01.jpg scan_box=1078,169,1242,222 size=700x226
2026-12-03 12:12:58 UTC  CROP  P07 P07_c01.jpg scan_box=1233,166,1294,223 size=700x654
2026-12-03 12:12:58 UTC  CROP  P09 P09_c01.jpg scan_box=990,214,1479,264 size=700x72
2026-12-03 12:12:58 UTC  CROP  P10 P10_c01.jpg scan_box=1614,161,1783,242 size=700x336
2026-12-03 12:12:58 UTC  CROP  P11 P11_c01.jpg scan_box=515,242,597,290 size=700x410
2026-12-03 12:12:58 UTC  CROP  P12 P12_c01.jpg scan_box=701,239,770,292 size=700x538
2026-12-03 12:12:58 UTC  CROP  P13 P13_c01.jpg scan_box=1022,244,1146,302 size=700x327
2026-12-03 12:12:58 UTC  CROP  P14 P14_c01.jpg scan_box=219,291,396,345 size=700x214
2026-12-03 12:12:59 UTC  CROP  P17 P17_c01.jpg scan_box=1457,373,1823,431 size=700x111 on=page.jpg
2026-12-03 12:12:59 UTC  CROP  P18 P18_c01.jpg scan_box=248,476,517,547 size=700x185
2026-12-03 12:12:59 UTC  CROP  P20 P20_c01.jpg scan_box=1375,468,1487,533 size=700x406
2026-12-03 12:12:59 UTC  CROP  P21 P21_c01.jpg scan_box=418,536,764,610 size=700x150
2026-12-03 12:12:59 UTC  CROP  P22 P22_c01.jpg scan_box=1001,541,1416,618 size=700x130
2026-12-03 12:12:59 UTC  CROP  P25 P25_c01.jpg scan_box=599,602,1305,674 size=700x71
2026-12-03 12:12:59 UTC  CROP  P26 P26_c01.jpg scan_box=920,708,1435,762 size=700x73
2026-12-03 12:13:00 UTC  CROP  P27 P27_c01.jpg scan_box=500,742,803,808 size=700x152
2026-12-03 12:13:00 UTC  CROP  P28 P28_c01.jpg scan_box=886,801,1157,881 size=700x207
2026-12-03 12:13:00 UTC  CROP  P29 P29_c01.jpg scan_box=272,892,368,947 size=700x401
2026-12-03 12:13:00 UTC  CROP  P30 P30_c01.jpg scan_box=513,970,604,1015 size=700x346
2026-12-03 12:13:00 UTC  CROP  P32 P32_c01.jpg scan_box=1243,946,1293,1000 size=648x700
2026-12-03 12:13:00 UTC  CROP  P33 P33_c01.jpg scan_box=1293,947,1380,1003 size=700x451
2026-12-03 12:13:01 UTC  CROP  P35 P35_c01.jpg scan_box=434,1203,523,1272 size=700x543
2026-12-03 12:13:01 UTC  CROP  P36 P36_c01.jpg scan_box=829,1189,1004,1255 size=700x264
2026-12-03 12:13:01 UTC  CROP  P37 P37_c01.jpg scan_box=283,1284,384,1380 size=700x665
2026-12-03 12:13:01 UTC  CROP  P38 P38_c01.jpg scan_box=981,1279,1052,1340 size=700x601
2026-12-03 12:13:01 UTC  CROP  P41 P41_c01.jpg scan_box=813,1389,953,1462 size=700x365
2026-12-03 12:13:01 UTC  CROP  P42 P42_c01.jpg scan_box=583,1466,745,1548 size=700x354
2026-12-03 12:13:01 UTC  CROP  P44 P44_c01.jpg scan_box=787,1492,1186,1560 size=700x119
2026-12-03 12:13:02 UTC  CROP  P46 P46_c01.jpg scan_box=1117,1523,1420,1644 size=700x280
2026-12-03 12:13:02 UTC  CROP  P47 P47_c01.jpg scan_box=878,1789,1162,1857 size=700x168
2026-12-03 12:13:02 UTC  CROP  P48 P48_c01.jpg scan_box=992,1899,1077,1997 size=607x700
2026-12-03 12:13:02 UTC  CROP  P49 P49_c01.jpg scan_box=351,2108,495,2195 size=700x423
2026-12-03 12:13:02 UTC  CROP  P50 P50_c01.jpg scan_box=26,640,238,750 size=700x363 on=G02
2026-12-03 12:13:33 UTC  CROP  P36 P36_c02.jpg scan_box=729,1178,852,1265 size=700x495
2026-12-03 12:13:33 UTC  CROP  P47 P47_c02.jpg scan_box=760,1790,961,1863 size=700x254
2026-12-03 12:13:33 UTC  CROP  P26 P26_c02.jpg scan_box=1182,703,1430,765 size=700x175
2026-12-03 12:13:33 UTC  CROP  P50 P50_c02.jpg scan_box=28,632,262,787 size=700x464 on=G02
2026-12-03 12:17:07 UTC  READINGS  places=38 letters=68 seen_sha256=0427e0435cff5ee69bbf3898460d6f0df1b062644a766b60d4770610a83bdce6
2026-12-03 12:23:49 UTC  APPLY-STOPPED  row P50: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is '\margin{Construire \deleted{\illegible{1}} les diviseurs ``linéair
2026-12-03 12:24:03 UTC  APPLY  places=38 changed=26 page_sha256=8abb5c2b454b5913ce1333f5f317d43b5ff4416a44b3c7d98730763d9df0f42b answers_sha256=0e3e4421ec2ba5ce1118c731f6f138221298c409eb9358f119d70a5f0e04b4ab unknown_commands=0
2026-12-03 12:24:03 UTC  DONE  all conditions hold
2026-12-03 12:25:39 UTC  DONE  all conditions hold
```
