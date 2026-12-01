# How the run worked: FIXS06_34_020

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_020

Page: cote 34, scan 20. Written by tools/done.py from out/progress.log, 2026-12-01 11:09:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:28:36 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=0
2026-12-01 10:29:05 UTC  CROP  P01 P01_c01.jpg scan_box=1139,151,1251,199 size=700x300
2026-12-01 10:29:05 UTC  CROP  P03 P03_c01.jpg scan_box=1179,192,1383,265 size=700x250
2026-12-01 10:29:05 UTC  CROP  P04 P04_c01.jpg scan_box=1455,212,1524,276 size=700x649
2026-12-01 10:29:05 UTC  CROP  P05 P05_c01.jpg scan_box=1154,415,1249,476 size=700x449
2026-12-01 10:29:05 UTC  CROP  P06 P06_c01.jpg scan_box=719,468,868,550 size=700x385
2026-12-01 10:29:06 UTC  CROP  P07 P07_c01.jpg scan_box=1215,479,1346,553 size=700x395
2026-12-01 10:29:06 UTC  CROP  P08 P08_c01.jpg scan_box=255,599,381,662 size=700x350
2026-12-01 10:29:06 UTC  CROP  P09 P09_c01.jpg scan_box=564,588,656,652 size=700x487
2026-12-01 10:29:06 UTC  CROP  P10 P10_c01.jpg scan_box=492,671,563,728 size=700x562
2026-12-01 10:29:06 UTC  CROP  P11 P11_c01.jpg scan_box=686,742,751,798 size=700x603
2026-12-01 10:29:07 UTC  CROP  P12 P12_c01.jpg scan_box=519,835,863,903 size=700x138
2026-12-01 10:29:07 UTC  CROP  P14 P14_c01.jpg scan_box=619,1261,1215,1331 size=700x82
2026-12-01 10:29:07 UTC  CROP  P15 P15_c01.jpg scan_box=480,1579,977,1641 size=700x87
2026-12-01 10:29:07 UTC  CROP  P16 P16_c01.jpg scan_box=903,1776,1211,1879 size=700x234
2026-12-01 10:29:07 UTC  CROP  P16 P16_c02.jpg scan_box=634,1776,905,1821 size=700x116
2026-12-01 10:29:08 UTC  CROP  P17 P17_c01.jpg scan_box=1327,1875,1414,1926 size=700x410
2026-12-01 10:29:08 UTC  CROP  P18 P18_c01.jpg scan_box=294,1946,372,2005 size=700x529
2026-12-01 10:29:08 UTC  CROP  P19 P19_c01.jpg scan_box=1495,1994,1563,2090 size=496x700
2026-12-01 10:29:08 UTC  CROP  P20 P20_c01.jpg scan_box=1088,2046,1232,2104 size=700x282
2026-12-01 10:29:08 UTC  CROP  P21 P21_c01.jpg scan_box=549,2081,632,2125 size=700x371
2026-12-01 10:29:09 UTC  CROP  P22 P22_c01.jpg scan_box=1451,2074,1646,2126 size=700x187
2026-12-01 10:29:45 UTC  CROP  P02 P02_c01.jpg scan_box=230,219,340,284 size=700x414
2026-12-01 10:29:45 UTC  CROP  P13 P13_c01.jpg scan_box=874,1078,1061,1156 size=700x292
2026-12-01 10:29:45 UTC  CROP  P15 P15_c02.jpg scan_box=753,1579,1125,1631 size=700x98
2026-12-01 10:30:14 UTC  READINGS  places=22 letters=34 seen_sha256=d29e69c174832880cb60f1cd29ec2290af3ad9b8c538077545170b66d8d6dc24
2026-12-01 10:31:00 UTC  CROP  P22 P22_c02.jpg scan_box=1449,2070,1555,2127 size=700x376
2026-12-01 10:31:00 UTC  CROP  P21 P21_c02.jpg scan_box=474,2092,634,2127 size=700x153
2026-12-01 10:31:01 UTC  CROP  P20 P20_c02.jpg scan_box=1087,2026,1254,2113 size=700x365 on=G07
2026-12-01 10:31:21 UTC  CROP  P01 P01_c02.jpg scan_box=1142,110,1237,190 size=700x589 on=page.jpg
2026-12-01 10:32:16 UTC  APPLY  places=22 changed=10 page_sha256=de5911bf460283e04da8861405ba84eff3e1c048df358eb2370156f336698451 answers_sha256=99136c121d9d7d6b0994db584c309149496c6f12e1a10c54c7acc8cf9f6f3616 unknown_commands=0
2026-12-01 10:32:16 UTC  DONE  all conditions hold
2026-12-01 11:09:20 UTC  APPLY  places=22 changed=10 page_sha256=cabbf969e4e1279fcbe1c6787754b288ca0a7e9b307306f1aafb5c29d2cc4e73 answers_sha256=66cea8ecf28f46ec353d3a91e6804de99c42edd087c53cefa09c43dc7805eef1 unknown_commands=0
2026-12-01 11:09:21 UTC  DONE  all conditions hold
```
