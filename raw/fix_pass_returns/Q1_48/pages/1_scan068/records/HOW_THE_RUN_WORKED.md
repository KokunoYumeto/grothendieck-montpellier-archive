# How the run worked: Q1_48_1_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_48_1_068

Page: cote 1, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 3 |
| open | 15 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 16 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 12 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 26 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:23 UTC  PLACES  places=36 pictures=7 his=8 placed_by_map=38
2026-12-02 08:31:19 UTC  CROP  P02 P02_c01.jpg scan_box=1166,62,1379,123 size=700x200
2026-12-02 08:31:19 UTC  CROP  P03 P03_c01.jpg scan_box=731,105,814,172 size=700x565
2026-12-02 08:31:20 UTC  CROP  P04 P04_c01.jpg scan_box=1132,121,1391,180 size=700x159
2026-12-02 08:31:20 UTC  CROP  P05 P05_c01.jpg scan_box=850,182,918,251 size=690x700
2026-12-02 08:31:20 UTC  CROP  P06 P06_c01.jpg scan_box=1013,191,1088,260 size=700x644
2026-12-02 08:31:20 UTC  CROP  P07 P07_c01.jpg scan_box=734,249,895,335 size=700x374
2026-12-02 08:31:20 UTC  CROP  P07 P07_c02.jpg scan_box=964,247,1238,364 size=700x299
2026-12-02 08:31:20 UTC  CROP  P07 P07_c03.jpg scan_box=1246,250,1488,359 size=700x315
2026-12-02 08:31:20 UTC  CROP  P08 P08_c01.jpg scan_box=636,359,748,426 size=700x419
2026-12-02 08:31:21 UTC  CROP  P09 P09_c01.jpg scan_box=1458,369,1551,446 size=700x580
2026-12-02 08:31:21 UTC  CROP  P10 P10_c01.jpg scan_box=567,426,783,501 size=700x243
2026-12-02 08:31:21 UTC  CROP  P10 P10_c02.jpg scan_box=914,415,1228,493 size=700x174
2026-12-02 08:31:21 UTC  CROP  P11 P11_c01.jpg scan_box=1153,431,1348,510 size=700x284
2026-12-02 08:31:21 UTC  CROP  P12 P12_c01.jpg scan_box=296,511,417,577 size=700x382
2026-12-02 08:31:21 UTC  CROP  P13 P13_c01.jpg scan_box=495,506,591,582 size=700x554
2026-12-02 08:31:21 UTC  CROP  P14 P14_c01.jpg scan_box=582,503,791,580 size=700x258
2026-12-02 08:31:22 UTC  CROP  P15 P15_c01.jpg scan_box=707,500,896,585 size=700x315
2026-12-02 08:31:22 UTC  CROP  P16 P16_c01.jpg scan_box=1183,513,1308,593 size=700x448
2026-12-02 08:31:22 UTC  CROP  P17 P17_c01.jpg scan_box=302,586,500,665 size=700x279
2026-12-02 08:31:22 UTC  CROP  P18 P18_c01.jpg scan_box=655,578,1049,658 size=700x142
2026-12-02 08:31:22 UTC  CROP  P19 P19_c01.jpg scan_box=1162,592,1562,700 size=700x189
2026-12-02 08:31:22 UTC  CROP  P20 P20_c01.jpg scan_box=763,699,1401,749 size=700x55
2026-12-02 08:31:22 UTC  CROP  P21 P21_c01.jpg scan_box=1516,785,1616,864 size=700x553
2026-12-02 08:31:23 UTC  CROP  P22 P22_c01.jpg scan_box=1124,847,1350,940 size=700x288
2026-12-02 08:31:23 UTC  CROP  P22 P22_c02.jpg scan_box=1335,849,1535,945 size=700x336
2026-12-02 08:31:23 UTC  CROP  P23 P23_c01.jpg scan_box=884,930,1206,1020 size=700x196
2026-12-02 08:31:23 UTC  CROP  P24 P24_c01.jpg scan_box=1536,961,1636,1027 size=700x462
2026-12-02 08:31:23 UTC  CROP  P25 P25_c01.jpg scan_box=981,1029,1103,1117 size=700x505
2026-12-02 08:31:23 UTC  CROP  P26 P26_c01.jpg scan_box=1546,1034,1651,1114 size=700x533
2026-12-02 08:31:23 UTC  CROP  P28 P28_c01.jpg scan_box=796,1246,1277,1334 size=700x128
2026-12-02 08:31:24 UTC  CROP  P29 P29_c01.jpg scan_box=927,1349,1287,1437 size=700x171
2026-12-02 08:31:24 UTC  CROP  P30 P30_c01.jpg scan_box=771,1436,926,1523 size=700x393
2026-12-02 08:31:24 UTC  CROP  P31 P31_c01.jpg scan_box=759,1523,1009,1611 size=700x246
2026-12-02 08:31:24 UTC  CROP  P32 P32_c01.jpg scan_box=360,1612,703,1683 size=700x145
2026-12-02 08:31:24 UTC  CROP  P35 P35_c01.jpg scan_box=831,1798,1021,1886 size=700x324
2026-12-02 08:31:24 UTC  CROP  P36 P36_c01.jpg scan_box=1376,1806,1606,1886 size=700x243
2026-12-02 08:31:25 UTC  CROP  P37 P37_c01.jpg scan_box=1311,2043,1495,2114 size=700x270
2026-12-02 08:31:25 UTC  CROP  P38 P38_c01.jpg scan_box=1518,2039,1607,2114 size=700x590
2026-12-02 08:32:52 UTC  READINGS  places=36 letters=72 seen_sha256=6ec1d793a91cfc628b104a827692817174f4f06bd88170d59a043a8c0c1bcae4
2026-12-02 08:34:07 UTC  CROP  P24 P24_c02.jpg scan_box=1506,947,1660,1047 size=700x455
2026-12-02 08:34:07 UTC  CROP  P28 P28_c02.jpg scan_box=1274,1247,1506,1323 size=700x229
2026-12-02 08:34:07 UTC  CROP  P37 P37_c02.jpg scan_box=1099,2031,1500,2122 size=700x159
2026-12-02 08:34:07 UTC  CROP  X01 X01_c01.jpg scan_box=303,582,655,670 size=700x175 on=G02
2026-12-02 08:37:09 UTC  APPLY  places=36 changed=8 page_sha256=2c7219ed937834dfe38e64e64622666cbb0f02cc0a25d3632002f721a81745d8 answers_sha256=ad8ccbdb2055f6e27f05ef836f0adc4bfe222330254df7889795edffef42cb0f unknown_commands=0
2026-12-02 08:37:09 UTC  DONE  all conditions hold
2026-12-02 08:53:30 UTC  DONE  all conditions hold
2026-12-02 08:55:36 UTC  DONE  all conditions hold
```
