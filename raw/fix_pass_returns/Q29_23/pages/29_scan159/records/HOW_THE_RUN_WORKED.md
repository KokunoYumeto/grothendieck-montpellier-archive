# How the run worked: Q29_23_29_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_23_29_159

Page: cote 29, scan 159. Written by tools/done.py from out/progress.log, 2026-12-03 09:22:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 47 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

47 places listed.

| by choice | places |
|---|---|
| a letter | 34 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 7 |
| SKELETON | 8 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 36 |
| low | 7 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 29 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:06:06 UTC  PLACES  places=47 pictures=5 his=5 placed_by_map=47
2026-12-03 09:07:46 UTC  CROP  P01 P01_c01.jpg scan_box=760,60,849,150 size=692x700
2026-12-03 09:07:46 UTC  CROP  P02 P02_c01.jpg scan_box=1276,85,1350,166 size=640x700
2026-12-03 09:07:47 UTC  CROP  P03 P03_c01.jpg scan_box=154,189,213,244 size=700x653
2026-12-03 09:07:47 UTC  CROP  P04 P04_c01.jpg scan_box=148,234,217,312 size=619x700
2026-12-03 09:07:47 UTC  CROP  P05 P05_c01.jpg scan_box=468,204,649,288 size=700x325
2026-12-03 09:07:47 UTC  CROP  P06 P06_c01.jpg scan_box=1237,215,1696,322 size=700x163
2026-12-03 09:07:47 UTC  CROP  P08 P08_c01.jpg scan_box=153,323,224,386 size=700x621
2026-12-03 09:07:47 UTC  CROP  P09 P09_c01.jpg scan_box=256,321,673,386 size=700x109
2026-12-03 09:07:47 UTC  CROP  P10 P10_c01.jpg scan_box=923,325,1040,384 size=700x353
2026-12-03 09:07:48 UTC  CROP  P11 P11_c01.jpg scan_box=1032,330,1090,393 size=644x700
2026-12-03 09:07:48 UTC  CROP  P13 P13_c01.jpg scan_box=1324,317,1695,391 size=700x140
2026-12-03 09:07:48 UTC  CROP  P14 P14_c01.jpg scan_box=152,379,222,441 size=700x620
2026-12-03 09:07:48 UTC  CROP  P15 P15_c01.jpg scan_box=148,431,223,492 size=700x569
2026-12-03 09:07:48 UTC  CROP  P16 P16_c01.jpg scan_box=331,437,410,490 size=700x470
2026-12-03 09:07:48 UTC  CROP  P17 P17_c01.jpg scan_box=1085,436,1698,497 size=700x70
2026-12-03 09:07:48 UTC  CROP  P18 P18_c01.jpg scan_box=152,494,219,557 size=700x658
2026-12-03 09:07:48 UTC  CROP  P19 P19_c01.jpg scan_box=917,478,1101,566 size=700x335
2026-12-03 09:07:49 UTC  CROP  P20 P20_c01.jpg scan_box=1281,569,1464,626 size=700x218
2026-12-03 09:07:49 UTC  CROP  P21 P21_c01.jpg scan_box=153,599,216,669 size=630x700
2026-12-03 09:07:49 UTC  CROP  P23 P23_c01.jpg scan_box=961,579,1101,672 size=700x465
2026-12-03 09:07:49 UTC  CROP  P24 P24_c01.jpg scan_box=521,659,781,729 size=700x188
2026-12-03 09:07:49 UTC  CROP  P25 P25_c01.jpg scan_box=150,809,214,873 size=700x700
2026-12-03 09:07:49 UTC  CROP  P26 P26_c01.jpg scan_box=1332,787,1611,864 size=700x193
2026-12-03 09:07:49 UTC  CROP  P27 P27_c01.jpg scan_box=156,1026,228,1124 size=514x700
2026-12-03 09:07:50 UTC  CROP  P28 P28_c01.jpg scan_box=407,1013,839,1104 size=700x147
2026-12-03 09:07:50 UTC  CROP  P31 P31_c01.jpg scan_box=736,1104,856,1182 size=700x455
2026-12-03 09:07:50 UTC  CROP  P32 P32_c01.jpg scan_box=850,1090,1196,1168 size=700x158
2026-12-03 09:07:50 UTC  CROP  P36 P36_c01.jpg scan_box=1278,1186,1476,1304 size=700x417
2026-12-03 09:07:50 UTC  CROP  P37 P37_c01.jpg scan_box=1195,1274,1688,1365 size=700x129
2026-12-03 09:07:50 UTC  CROP  P38 P38_c01.jpg scan_box=1022,1357,1411,1434 size=700x139
2026-12-03 09:07:50 UTC  CROP  P39 P39_c01.jpg scan_box=1343,1396,1633,1479 size=700x200
2026-12-03 09:07:51 UTC  CROP  P45 P45_c01.jpg scan_box=270,1722,411,1823 size=700x501
2026-12-03 09:07:51 UTC  CROP  P46 P46_c01.jpg scan_box=247,1801,593,2080 size=700x564 on=page.jpg
2026-12-03 09:07:51 UTC  CROP  P47 P47_c01.jpg scan_box=944,1795,1430,1870 size=700x108
2026-12-03 09:10:02 UTC  READINGS  places=47 letters=94 seen_sha256=0a03d7a47a023779f2c7eeaea23db3fdcf2564bc11cf90fc8fe4a44cccb46e72
2026-12-03 09:13:48 UTC  CROP  P08 P08_c02.jpg scan_box=251,330,311,385 size=700x642
2026-12-03 09:13:48 UTC  CROP  P09 P09_c02.jpg scan_box=498,328,660,384 size=700x242
2026-12-03 09:13:48 UTC  CROP  P10 P10_c02.jpg scan_box=929,327,983,386 size=641x700
2026-12-03 09:13:48 UTC  CROP  P17 P17_c02.jpg scan_box=1205,448,1324,499 size=700x300
2026-12-03 09:13:48 UTC  CROP  P17 P17_c03.jpg scan_box=1467,455,1567,498 size=700x301
2026-12-03 09:13:49 UTC  CROP  P32 P32_c02.jpg scan_box=1150,1084,1376,1164 size=700x248
2026-12-03 09:13:49 UTC  CROP  P41 P41_c01.jpg scan_box=463,1637,546,1712 size=700x633
2026-12-03 09:13:49 UTC  CROP  X01 X01_c01.jpg scan_box=339,580,778,670 size=700x144 on=G02
2026-12-03 09:13:49 UTC  CROP  X02 X02_c01.jpg scan_box=626,1439,712,1509 size=700x570 on=G04
2026-12-03 09:15:41 UTC  CROP  X01 X01_c02.jpg scan_box=1224,1003,1490,1107 size=700x274 on=G04
2026-12-03 09:15:41 UTC  CROP  P38 P38_c02.jpg scan_box=1033,1361,1228,1443 size=700x294
2026-12-03 09:15:41 UTC  CROP  X03 X03_c01.jpg scan_box=829,1629,1038,1700 size=700x238 on=G05
2026-12-03 09:16:26 UTC  CROP  X01 X01_c03.jpg scan_box=632,786,930,864 size=700x183 on=G03
2026-12-03 09:19:43 UTC  APPLY  places=47 changed=14 page_sha256=4141a5cfad402e1a3426d3a608c11ddefb36f95fcb8ddc5beb9aa606ada1f847 answers_sha256=c745e6cdd62becd280aa839888da1bb83e7e94ee350a072af874046937f66212 unknown_commands=0
2026-12-03 09:19:43 UTC  DONE  all conditions hold
2026-12-03 09:21:28 UTC  APPLY  places=47 changed=14 page_sha256=4141a5cfad402e1a3426d3a608c11ddefb36f95fcb8ddc5beb9aa606ada1f847 answers_sha256=1d8710ae9a5ba95487b2b679a97f3c28212ab54add0394331109af1bfd997b92 unknown_commands=0
2026-12-03 09:21:28 UTC  DONE  all conditions hold
2026-12-03 09:22:03 UTC  DONE  all conditions hold
```
