# How the run worked: Q156x7_17_156-7_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_17_156-7_090

Page: cote 156-7, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:08:49 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-03 14:10:34 UTC  CROP  P01 P01_c01.jpg scan_box=1111,360,1270,443 size=700x365
2026-12-03 14:10:35 UTC  CROP  P01 P01_c02.jpg scan_box=1255,355,1637,489 size=700x246
2026-12-03 14:10:35 UTC  CROP  P01 P01_c03.jpg scan_box=1301,265,1467,361 size=700x405
2026-12-03 14:10:35 UTC  CROP  P03 P03_c01.jpg scan_box=1092,559,1653,792 size=700x291
2026-12-03 14:10:35 UTC  CROP  P05 P05_c01.jpg scan_box=588,990,1306,1124 size=700x131
2026-12-03 14:10:35 UTC  CROP  P08 P08_c01.jpg scan_box=448,1421,557,1500 size=700x507
2026-12-03 14:10:35 UTC  CROP  P09 P09_c01.jpg scan_box=599,1370,1208,1472 size=700x117 on=G03
2026-12-03 14:10:36 UTC  CROP  P10 P10_c01.jpg scan_box=1252,1335,1648,1448 size=700x200
2026-12-03 14:10:36 UTC  CROP  P12 P12_c01.jpg scan_box=684,1565,842,1642 size=700x341
2026-12-03 14:10:36 UTC  CROP  P13 P13_c01.jpg scan_box=1395,1463,1643,1583 size=700x339
2026-12-03 14:10:36 UTC  CROP  P14 P14_c01.jpg scan_box=245,1633,1206,1736 size=700x75
2026-12-03 14:10:36 UTC  CROP  P15 P15_c01.jpg scan_box=250,1671,1083,1773 size=700x86
2026-12-03 14:10:37 UTC  CROP  P16 P16_c01.jpg scan_box=584,1749,1025,1907 size=700x251
2026-12-03 14:10:37 UTC  CROP  P17 P17_c01.jpg scan_box=250,1943,578,2068 size=700x267
2026-12-03 14:10:37 UTC  CROP  P18 P18_c01.jpg scan_box=245,2057,523,2182 size=700x315
2026-12-03 14:10:37 UTC  CROP  P18 P18_c02.jpg scan_box=564,2009,764,2118 size=700x382
2026-12-03 14:10:37 UTC  CROP  P26 P26_c01.jpg scan_box=342,365,773,478 size=700x184 on=G01
2026-12-03 14:10:37 UTC  CROP  P28 P28_c01.jpg scan_box=23,455,328,749 size=700x675
2026-12-03 14:10:37 UTC  CROP  P29 P29_c01.jpg scan_box=14,1233,354,1592 size=663x700 on=G03
2026-12-03 14:10:38 UTC  CROP  P30 P30_c01.jpg scan_box=0,1543,249,2007 size=376x700 on=G03
2026-12-03 14:12:52 UTC  READINGS  places=17 letters=32 seen_sha256=28972cde996f11892219587ec7efe3ef20547b5e3c38085ef19a275350544961
2026-12-03 14:13:56 UTC  CROP  P03 P03_c02.jpg scan_box=256,690,621,823 size=700x255
2026-12-03 14:13:56 UTC  CROP  P01 P01_c04.jpg scan_box=1149,410,1350,485 size=700x261
2026-12-03 14:13:56 UTC  CROP  P28 P28_c02.jpg scan_box=1096,564,1654,789 size=700x282 on=G01
2026-12-03 14:13:56 UTC  CROP  P18 P18_c03.jpg scan_box=1114,2004,1374,2099 size=700x256 on=G03
2026-12-03 14:13:57 UTC  CROP  X01 X01_c01.jpg scan_box=572,169,926,259 size=700x178 on=G01
2026-12-03 14:15:03 UTC  CROP  X02 X02_c01.jpg scan_box=260,1714,641,1782 size=700x125 on=G03
2026-12-03 14:17:18 UTC  APPLY  places=17 changed=11 page_sha256=db14b82ecdd186e1e38d58c970398f928963e77037971d93fe9ead257465f8ff answers_sha256=7fbb268c0bcf7456ddd6bc530e9909c00e1e563941860136f9ca832a29840644 unknown_commands=0
2026-12-03 14:17:19 UTC  DONE  all conditions hold
```
