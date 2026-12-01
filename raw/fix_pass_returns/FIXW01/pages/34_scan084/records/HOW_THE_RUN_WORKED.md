# How the run worked: FIXW01_34_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_084

Page: cote 34, scan 84. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 13 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 27 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## The log

```
2026-11-30 12:52:32 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=38
2026-11-30 12:53:14 UTC  CROP  P05 P05_c01.jpg scan_box=394,481,701,559 size=700x178 on=G02
2026-11-30 12:53:14 UTC  CROP  P05 P05_c02.jpg scan_box=391,632,660,797 size=700x429 on=G03
2026-11-30 12:53:14 UTC  CROP  P07 P07_c01.jpg scan_box=1482,515,1637,586 size=700x321
2026-11-30 12:53:15 UTC  CROP  P10 P10_c01.jpg scan_box=1044,720,1204,791 size=700x311
2026-11-30 12:53:15 UTC  CROP  P11 P11_c01.jpg scan_box=1314,718,1485,819 size=700x413
2026-11-30 12:53:15 UTC  CROP  P12 P12_c01.jpg scan_box=574,832,866,911 size=700x189
2026-11-30 12:53:15 UTC  CROP  P13 P13_c01.jpg scan_box=987,820,1335,921 size=700x203
2026-11-30 12:53:15 UTC  CROP  P15 P15_c01.jpg scan_box=855,1000,1056,1100 size=700x348
2026-11-30 12:53:15 UTC  CROP  P18 P18_c01.jpg scan_box=1019,1088,1470,1155 size=700x104
2026-11-30 12:53:15 UTC  CROP  P19 P19_c01.jpg scan_box=987,1170,1040,1235 size=571x700
2026-11-30 12:53:15 UTC  CROP  P23 P23_c01.jpg scan_box=523,1482,930,1581 size=700x170
2026-11-30 12:53:15 UTC  CROP  P24 P24_c01.jpg scan_box=295,1591,377,1646 size=700x470
2026-11-30 12:53:15 UTC  CROP  P25 P25_c01.jpg scan_box=514,1672,931,1774 size=700x171
2026-11-30 12:53:15 UTC  CROP  P25 P25_c02.jpg scan_box=1171,1670,1476,1757 size=700x200
2026-11-30 12:53:16 UTC  CROP  P26 P26_c01.jpg scan_box=507,1778,839,1869 size=700x192
2026-11-30 12:53:16 UTC  CROP  P26 P26_c02.jpg scan_box=866,1772,1217,1871 size=700x197
2026-11-30 12:53:31 UTC  CROP  P03 P03_c01.jpg scan_box=264,192,751,355 size=700x234
2026-11-30 12:53:31 UTC  CROP  P03 P03_c02.jpg scan_box=1223,193,1654,297 size=700x169
2026-11-30 12:53:31 UTC  CROP  P08 P08_c01.jpg scan_box=930,660,1175,703 size=700x123
2026-11-30 12:53:31 UTC  CROP  P09 P09_c01.jpg scan_box=1519,661,1636,716 size=700x329
2026-11-30 12:53:31 UTC  CROP  P16 P16_c01.jpg scan_box=288,1102,469,1152 size=700x193
2026-11-30 12:53:31 UTC  CROP  P17 P17_c01.jpg scan_box=635,1089,958,1138 size=700x106
2026-11-30 12:53:31 UTC  CROP  P20 P20_c01.jpg scan_box=288,1340,505,1412 size=700x232
2026-11-30 12:53:32 UTC  CROP  P21 P21_c01.jpg scan_box=787,1332,845,1369 size=700x447
2026-11-30 12:53:32 UTC  CROP  P22 P22_c01.jpg scan_box=1055,1311,1492,1402 size=700x146
2026-11-30 12:53:32 UTC  CROP  P27 P27_c01.jpg scan_box=517,1859,763,1962 size=700x293
2026-11-30 12:53:32 UTC  CROP  P30 P30_c01.jpg scan_box=306,1960,436,2053 size=700x501
2026-11-30 12:53:32 UTC  CROP  P31 P31_c01.jpg scan_box=586,1960,674,2012 size=700x414
2026-11-30 12:53:32 UTC  CROP  P32 P32_c01.jpg scan_box=929,1960,986,2010 size=700x614
2026-11-30 12:53:32 UTC  CROP  P33 P33_c01.jpg scan_box=1360,1945,1419,2012 size=616x700
2026-11-30 12:53:32 UTC  CROP  P34 P34_c01.jpg scan_box=1419,1957,1484,2020 size=700x678
2026-11-30 12:53:32 UTC  CROP  P36 P36_c01.jpg scan_box=1519,1915,1664,2023 size=700x521
2026-11-30 12:53:32 UTC  CROP  P38 P38_c01.jpg scan_box=697,2026,1033,2102 size=700x158
2026-11-30 12:53:32 UTC  CROP  P38 P38_c02.jpg scan_box=1102,2027,1554,2110 size=700x129
2026-11-30 12:53:57 UTC  CROP  P16 P16_c02.jpg scan_box=1503,1024,1646,1079 size=700x269 on=G04
2026-11-30 12:53:57 UTC  CROP  P17 P17_c02.jpg scan_box=519,1082,966,1144 size=700x97
2026-11-30 12:53:57 UTC  CROP  P37 P37_c01.jpg scan_box=303,1949,508,2052 size=700x352
2026-11-30 12:53:57 UTC  CROP  P37 P37_c02.jpg scan_box=1482,1905,1670,2016 size=700x413
2026-11-30 12:53:57 UTC  CROP  P08 P08_c02.jpg scan_box=927,648,1177,732 size=700x235
2026-11-30 12:53:57 UTC  CROP  P05 P05_c03.jpg scan_box=601,476,689,553 size=700x612 on=G02
2026-11-30 12:53:57 UTC  CROP  P23 P23_c02.jpg scan_box=802,1478,943,1567 size=700x442
2026-11-30 12:53:58 UTC  CROP  P30 P30_c02.jpg scan_box=269,1948,471,2081 size=700x461
2026-11-30 12:54:50 UTC  READINGS  places=38 letters=62 seen_sha256=bb153a6e5ef244445b0f4d0f9098a8b2aa8f05d62ea9ceee40375193f928353c
2026-11-30 12:55:09 UTC  CROP  P03 P03_c03.jpg scan_box=1033,208,1395,301 size=700x180
2026-11-30 12:55:09 UTC  CROP  P03 P03_c04.jpg scan_box=536,284,986,356 size=700x112
2026-11-30 12:55:09 UTC  CROP  P06 P06_c01.jpg scan_box=1029,518,1181,588 size=700x322
2026-11-30 12:55:10 UTC  CROP  P14 P14_c01.jpg scan_box=649,999,723,1071 size=700x681
2026-11-30 12:55:10 UTC  CROP  P26 P26_c03.jpg scan_box=513,1778,613,1851 size=700x511
2026-11-30 12:55:10 UTC  CROP  P38 P38_c03.jpg scan_box=1028,2025,1092,2099 size=605x700
2026-11-30 12:56:35 UTC  APPLY  places=38 changed=18 page_sha256=40dc321c367daa7b1eed9d46cf87051109bbb5ddfcfe79b5acc351ac105fb92b answers_sha256=5515542b6664fa744c2cc1b618bff8f6f94933da7fe0d7435881154670c9bbee unknown_commands=0
2026-11-30 12:56:35 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
