# How the run worked: Q46sm_05_53_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46sm_05_53_030

Page: cote 53, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 8 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 18 |
| low | 9 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 25 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:18 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=36
2026-12-02 15:55:15 UTC  CROP  P01 P01_c01.jpg scan_box=477,162,732,228 size=700x181
2026-12-02 15:55:15 UTC  CROP  P02 P02_c01.jpg scan_box=1021,165,1094,230 size=700x623
2026-12-02 15:55:15 UTC  CROP  P03 P03_c01.jpg scan_box=673,220,771,284 size=700x457
2026-12-02 15:55:16 UTC  CROP  P04 P04_c01.jpg scan_box=1308,237,1371,309 size=612x700
2026-12-02 15:55:16 UTC  CROP  P05 P05_c01.jpg scan_box=349,294,694,375 size=700x164
2026-12-02 15:55:16 UTC  CROP  P06 P06_c01.jpg scan_box=1113,302,1182,370 size=700x690
2026-12-02 15:55:16 UTC  CROP  P07 P07_c01.jpg scan_box=1404,311,1500,371 size=700x438
2026-12-02 15:55:16 UTC  CROP  P08 P08_c01.jpg scan_box=1573,292,1687,371 size=700x485
2026-12-02 15:55:16 UTC  CROP  P09 P09_c01.jpg scan_box=426,374,710,441 size=700x165
2026-12-02 15:55:17 UTC  CROP  P10 P10_c01.jpg scan_box=1085,440,1282,517 size=700x274
2026-12-02 15:55:17 UTC  CROP  P11 P11_c01.jpg scan_box=637,519,733,580 size=700x445
2026-12-02 15:55:17 UTC  CROP  P12 P12_c01.jpg scan_box=250,591,709,727 size=700x207
2026-12-02 15:55:17 UTC  CROP  P13 P13_c01.jpg scan_box=1221,639,1470,714 size=700x211
2026-12-02 15:55:17 UTC  CROP  P14 P14_c01.jpg scan_box=738,718,855,781 size=700x377
2026-12-02 15:55:17 UTC  CROP  P15 P15_c01.jpg scan_box=1535,705,1592,784 size=505x700
2026-12-02 15:55:17 UTC  CROP  P16 P16_c01.jpg scan_box=264,775,987,852 size=700x75
2026-12-02 15:55:18 UTC  CROP  P17 P17_c01.jpg scan_box=1214,779,1705,890 size=700x158
2026-12-02 15:55:18 UTC  CROP  P18 P18_c01.jpg scan_box=990,864,1674,933 size=700x71
2026-12-02 15:55:18 UTC  CROP  P19 P19_c01.jpg scan_box=1145,910,1306,981 size=700x309
2026-12-02 15:56:36 UTC  CROP  P20 P20_c01.jpg scan_box=699,996,780,1060 size=700x553
2026-12-02 15:56:36 UTC  CROP  P21 P21_c01.jpg scan_box=440,1068,727,1150 size=700x200
2026-12-02 15:56:37 UTC  CROP  P22 P22_c01.jpg scan_box=1340,1125,1440,1203 size=700x546
2026-12-02 15:56:37 UTC  CROP  P23 P23_c01.jpg scan_box=1449,1114,1698,1200 size=700x242
2026-12-02 15:56:37 UTC  CROP  P24 P24_c01.jpg scan_box=1294,1194,1359,1281 size=523x700
2026-12-02 15:56:37 UTC  CROP  P25 P25_c01.jpg scan_box=1368,1263,1466,1334 size=700x507
2026-12-02 15:56:37 UTC  CROP  P26 P26_c01.jpg scan_box=493,1332,859,1423 size=700x174
2026-12-02 15:56:38 UTC  CROP  P27 P27_c01.jpg scan_box=1047,1331,1141,1404 size=700x544
2026-12-02 15:56:38 UTC  CROP  P28 P28_c01.jpg scan_box=731,1438,1085,1523 size=700x168
2026-12-02 15:56:38 UTC  CROP  P29 P29_c01.jpg scan_box=1099,1472,1166,1534 size=700x648
2026-12-02 15:56:38 UTC  CROP  P29 P29_c02.jpg scan_box=1429,1612,1482,1671 size=629x700
2026-12-02 15:56:38 UTC  CROP  P30 P30_c01.jpg scan_box=841,1540,902,1606 size=647x700
2026-12-02 15:56:39 UTC  CROP  P31 P31_c01.jpg scan_box=1212,1533,1365,1607 size=700x339
2026-12-02 15:56:39 UTC  CROP  P32 P32_c01.jpg scan_box=633,1680,717,1746 size=700x550
2026-12-02 15:56:39 UTC  CROP  P33 P33_c01.jpg scan_box=853,1786,958,1889 size=700x687
2026-12-02 15:56:39 UTC  CROP  P34 P34_c01.jpg scan_box=1482,1773,1602,1881 size=700x630
2026-12-02 15:56:39 UTC  CROP  P35 P35_c01.jpg scan_box=969,1875,1051,1956 size=700x691
2026-12-02 15:56:40 UTC  CROP  P36 P36_c01.jpg scan_box=1138,1860,1356,1965 size=700x337
2026-12-02 15:58:57 UTC  READINGS  places=36 letters=72 seen_sha256=c317ae9de1c52040cb567444329e207de096cd9952fb12b2ff7b3da141d7d6fc
2026-12-02 16:00:25 UTC  CROP  P05 P05_c02.jpg scan_box=532,302,692,375 size=700x319
2026-12-02 16:00:26 UTC  CROP  P05 P05_c03.jpg scan_box=1302,1887,1495,1948 size=700x221 on=G06
2026-12-02 16:00:26 UTC  CROP  P03 P03_c02.jpg scan_box=692,239,864,297 size=700x236
2026-12-02 16:00:26 UTC  CROP  X01 X01_c01.jpg scan_box=1409,1607,1520,1677 size=700x441 on=G05
2026-12-02 16:02:57 UTC  CROP  X02 X02_c01.jpg scan_box=504,306,641,371 size=700x332 on=G01
2026-12-02 16:21:37 UTC  APPLY  places=36 changed=13 page_sha256=af72bd343ef83286032ffd435395856683b7c87134d58d33800d763dcffaff64 answers_sha256=ef5dc31ccefa5337df0198efc5e2472cb0ce4dfbb8ae0aabdd96c7897ae902ba unknown_commands=0
2026-12-02 16:21:37 UTC  DONE  all conditions hold
2026-12-02 16:28:00 UTC  DONE  all conditions hold
```
