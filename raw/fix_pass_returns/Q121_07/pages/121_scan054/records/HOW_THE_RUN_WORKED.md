# How the run worked: Q121_07_121_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_07_121_054

Page: cote 121, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 13 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:27 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=42
2026-12-02 08:18:13 UTC  CROP  P02 P02_c01.jpg scan_box=457,178,635,235 size=700x224
2026-12-02 08:18:13 UTC  CROP  P03 P03_c01.jpg scan_box=278,259,333,318 size=653x700
2026-12-02 08:18:13 UTC  CROP  P04 P04_c01.jpg scan_box=606,320,680,391 size=700x672
2026-12-02 08:18:13 UTC  CROP  P05 P05_c01.jpg scan_box=763,306,936,391 size=700x344
2026-12-02 08:18:14 UTC  CROP  P06 P06_c01.jpg scan_box=1279,314,1354,394 size=656x700
2026-12-02 08:18:14 UTC  CROP  P07 P07_c01.jpg scan_box=1413,306,1636,399 size=700x292
2026-12-02 08:18:14 UTC  CROP  P08 P08_c01.jpg scan_box=1458,383,1607,456 size=700x343
2026-12-02 08:18:14 UTC  CROP  P10 P10_c01.jpg scan_box=1078,578,1412,633 size=700x115
2026-12-02 08:18:14 UTC  CROP  P11 P11_c01.jpg scan_box=1449,538,1664,618 size=700x260
2026-12-02 08:18:15 UTC  CROP  P12 P12_c01.jpg scan_box=871,675,1125,740 size=700x179
2026-12-02 08:18:15 UTC  CROP  P13 P13_c01.jpg scan_box=784,793,955,839 size=700x188
2026-12-02 08:18:47 UTC  CROP  P14 P14_c01.jpg scan_box=424,937,663,1123 size=700x545
2026-12-02 08:18:47 UTC  CROP  P15 P15_c01.jpg scan_box=911,952,1238,1122 size=700x364
2026-12-02 08:18:47 UTC  CROP  P16 P16_c01.jpg scan_box=168,1218,303,1315 size=700x503
2026-12-02 08:18:47 UTC  CROP  P17 P17_c01.jpg scan_box=1082,1116,1175,1208 size=700x692
2026-12-02 08:18:48 UTC  CROP  P18 P18_c01.jpg scan_box=350,1227,632,1309 size=700x204
2026-12-02 08:18:48 UTC  CROP  P21 P21_c01.jpg scan_box=1087,1294,1518,1371 size=700x125
2026-12-02 08:18:48 UTC  CROP  P24 P24_c01.jpg scan_box=352,1489,561,1552 size=700x211
2026-12-02 08:18:48 UTC  CROP  P26 P26_c01.jpg scan_box=704,1479,770,1538 size=700x626
2026-12-02 08:18:48 UTC  CROP  P29 P29_c01.jpg scan_box=1306,1602,1608,1663 size=700x141
2026-12-02 08:18:48 UTC  CROP  P31 P31_c01.jpg scan_box=910,1645,1092,1721 size=700x292
2026-12-02 08:18:49 UTC  CROP  P33 P33_c01.jpg scan_box=365,1727,678,1783 size=700x125
2026-12-02 08:18:49 UTC  CROP  P35 P35_c01.jpg scan_box=595,1791,1048,1860 size=700x107
2026-12-02 08:18:49 UTC  CROP  P37 P37_c01.jpg scan_box=238,1966,536,2031 size=700x153
2026-12-02 08:18:49 UTC  CROP  P38 P38_c01.jpg scan_box=541,1991,768,2094 size=700x318
2026-12-02 08:18:49 UTC  CROP  P39 P39_c01.jpg scan_box=929,2006,1146,2099 size=700x300
2026-12-02 08:18:49 UTC  CROP  P40 P40_c01.jpg scan_box=953,2091,1145,2153 size=700x226
2026-12-02 08:18:49 UTC  CROP  P40 P40_c02.jpg scan_box=1247,2089,1521,2149 size=700x153
2026-12-02 08:18:50 UTC  CROP  P41 P41_c01.jpg scan_box=579,2206,652,2263 size=700x547
2026-12-02 08:19:56 UTC  READINGS  places=29 letters=58 seen_sha256=5305fa5a1f39ebacf770bf0698467bb934a37771c168fbf3640d751f2bc063de
2026-12-02 08:20:56 UTC  CROP  P02 P02_c02.jpg scan_box=541,171,866,246 size=700x162
2026-12-02 08:20:56 UTC  CROP  X01 X01_c01.jpg scan_box=924,495,1146,577 size=700x259 on=G02
2026-12-02 08:20:56 UTC  CROP  P34 P34_c01.jpg scan_box=1247,1721,1497,1790 size=700x193 on=G06
2026-12-02 08:20:57 UTC  CROP  P36 P36_c01.jpg scan_box=972,1840,1229,1923 size=700x226 on=G06
2026-12-02 08:20:57 UTC  CROP  X02 X02_c01.jpg scan_box=970,1552,1191,1655 size=700x326 on=G06
2026-12-02 08:22:24 UTC  CROP  X03 X03_c01.jpg scan_box=365,1732,440,1787 size=700x513 on=G06
2026-12-02 08:24:22 UTC  APPLY  places=29 changed=20 page_sha256=e1e99ad32ffdef7a46ff369bb1e83fef1e899a04bb33ff10f9cb388766688c67 answers_sha256=59e616fbd0856b531f2f224b5d582001e0d41e9b3b06dfe829af9cd5956ba25a unknown_commands=0
2026-12-02 08:24:22 UTC  DONE  all conditions hold
2026-12-02 09:07:26 UTC  DONE  all conditions hold
```
