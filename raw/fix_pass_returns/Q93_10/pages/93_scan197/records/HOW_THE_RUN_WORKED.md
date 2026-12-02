# How the run worked: Q93_10_93_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_10_93_197

Page: cote 93, scan 197. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:33 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=34
2026-12-02 08:57:22 UTC  CROP  P01 P01_c01.jpg scan_box=771,148,914,225 size=700x377
2026-12-02 08:57:22 UTC  CROP  P01 P01_c02.jpg scan_box=933,139,1064,222 size=700x444
2026-12-02 08:57:23 UTC  CROP  P02 P02_c01.jpg scan_box=270,353,594,423 size=700x151
2026-12-02 08:57:23 UTC  CROP  P02 P02_c02.jpg scan_box=743,339,909,414 size=700x316
2026-12-02 08:57:23 UTC  CROP  P02 P02_c03.jpg scan_box=1026,331,1241,410 size=700x257
2026-12-02 08:57:23 UTC  CROP  P03 P03_c01.jpg scan_box=1421,487,1510,557 size=700x551
2026-12-02 08:57:23 UTC  CROP  P04 P04_c01.jpg scan_box=1529,580,1612,629 size=700x413
2026-12-02 08:57:24 UTC  CROP  P05 P05_c01.jpg scan_box=1026,651,1574,739 size=700x112
2026-12-02 08:57:24 UTC  CROP  P06 P06_c01.jpg scan_box=507,770,567,858 size=477x700
2026-12-02 08:57:24 UTC  CROP  P07 P07_c01.jpg scan_box=1158,869,1270,932 size=700x394
2026-12-02 08:57:24 UTC  CROP  P07 P07_c02.jpg scan_box=1311,831,1465,922 size=700x414
2026-12-02 08:57:24 UTC  CROP  P08 P08_c01.jpg scan_box=1445,822,1632,923 size=700x378
2026-12-02 08:57:25 UTC  CROP  P10 P10_c01.jpg scan_box=806,940,1087,1017 size=700x192
2026-12-02 08:57:25 UTC  CROP  P11 P11_c01.jpg scan_box=1108,958,1173,1039 size=562x700
2026-12-02 08:57:25 UTC  CROP  P12 P12_c01.jpg scan_box=1317,948,1491,1025 size=700x310
2026-12-02 08:57:25 UTC  CROP  P14 P14_c01.jpg scan_box=319,1159,385,1231 size=642x700
2026-12-02 08:57:25 UTC  CROP  P15 P15_c01.jpg scan_box=522,1138,705,1220 size=700x314
2026-12-02 08:57:25 UTC  CROP  P16 P16_c01.jpg scan_box=264,1210,634,1267 size=700x108
2026-12-02 08:57:26 UTC  CROP  P17 P17_c01.jpg scan_box=306,1256,373,1324 size=690x700
2026-12-02 08:57:26 UTC  CROP  P18 P18_c01.jpg scan_box=1352,1217,1416,1288 size=631x700
2026-12-02 08:57:26 UTC  CROP  P19 P19_c01.jpg scan_box=1230,1474,1411,1542 size=700x263
2026-12-02 08:57:26 UTC  CROP  P20 P20_c01.jpg scan_box=1355,1426,1555,1513 size=700x304
2026-12-02 08:57:26 UTC  CROP  P21 P21_c01.jpg scan_box=605,1554,719,1640 size=700x528
2026-12-02 08:57:26 UTC  CROP  P22 P22_c01.jpg scan_box=1312,1536,1481,1619 size=700x344
2026-12-02 08:57:27 UTC  CROP  P23 P23_c01.jpg scan_box=698,1645,889,1712 size=700x246
2026-12-02 08:57:27 UTC  CROP  P24 P24_c01.jpg scan_box=1112,1627,1177,1711 size=542x700
2026-12-02 08:57:27 UTC  CROP  P25 P25_c01.jpg scan_box=792,1830,1043,1890 size=700x167 on=G05
2026-12-02 08:57:27 UTC  CROP  P26 P26_c01.jpg scan_box=1312,1806,1457,1875 size=700x333 on=G05
2026-12-02 08:57:27 UTC  CROP  P28 P28_c01.jpg scan_box=803,1910,944,1973 size=700x313 on=G05
2026-12-02 08:57:28 UTC  CROP  P34 P34_c01.jpg scan_box=1385,2030,1536,2108 size=700x362
2026-12-02 08:57:28 UTC  CROP  P35 P35_c01.jpg scan_box=29,462,290,679 size=700x582 on=G02
2026-12-02 08:59:54 UTC  READINGS  places=27 letters=54 seen_sha256=4056c6f1c824fed2016f82d2ffc0f4734e031e1fdfe4c12629b86a0babc0a847
2026-12-02 09:02:04 UTC  CROP  X01 X01_c01.jpg scan_box=1313,950,1491,1026 size=700x299 on=G03
2026-12-02 09:04:09 UTC  APPLY  places=27 changed=10 page_sha256=b11b36dc5963b101f15bbaf068911fc493c7e470730eb51896d2cee751dcd1eb answers_sha256=c1e8d3b1840f6f3c4bf20263010d0ae739f2a7e30675883c587319892c37f9c6 unknown_commands=0
2026-12-02 09:04:10 UTC  DONE  all conditions hold
2026-12-02 09:05:33 UTC  DONE  all conditions hold
```
