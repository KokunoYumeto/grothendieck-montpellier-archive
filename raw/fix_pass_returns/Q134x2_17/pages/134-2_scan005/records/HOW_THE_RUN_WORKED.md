# How the run worked: Q134x2_17_134-2_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_17_134-2_005

Page: cote 134-2, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 11 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 14 |
| SKELETON | 3 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 24 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:09 UTC  PLACES  places=35 pictures=8 his=0 placed_by_map=37
2026-12-02 08:39:24 UTC  CROP  P01 P01_c01.jpg scan_box=576,143,707,202 size=700x315
2026-12-02 08:39:24 UTC  CROP  P02 P02_c01.jpg scan_box=602,209,661,273 size=645x700
2026-12-02 08:39:24 UTC  CROP  P04 P04_c01.jpg scan_box=252,700,290,741 size=649x700
2026-12-02 08:39:24 UTC  CROP  P07 P07_c01.jpg scan_box=303,958,584,1008 size=700x125
2026-12-02 08:39:25 UTC  CROP  P08 P08_c01.jpg scan_box=636,1082,757,1132 size=700x289
2026-12-02 08:39:25 UTC  CROP  P09 P09_c01.jpg scan_box=305,1139,378,1188 size=700x470
2026-12-02 08:39:25 UTC  CROP  P10 P10_c01.jpg scan_box=677,1181,881,1234 size=700x182
2026-12-02 08:39:25 UTC  CROP  P11 P11_c01.jpg scan_box=882,1297,1061,1372 size=700x293
2026-12-02 08:39:25 UTC  CROP  P12 P12_c01.jpg scan_box=1356,1323,1605,1408 size=700x239
2026-12-02 08:39:25 UTC  CROP  P13 P13_c01.jpg scan_box=1439,1359,1635,1392 size=700x118
2026-12-02 08:39:26 UTC  CROP  P14 P14_c01.jpg scan_box=1361,1381,1638,1408 size=700x68
2026-12-02 08:39:26 UTC  CROP  P15 P15_c01.jpg scan_box=303,1407,606,1463 size=700x129
2026-12-02 08:39:26 UTC  CROP  P16 P16_c01.jpg scan_box=310,1424,502,1465 size=700x149
2026-12-02 08:39:26 UTC  CROP  P17 P17_c01.jpg scan_box=982,1506,1210,1584 size=700x239
2026-12-02 08:39:26 UTC  CROP  P18 P18_c01.jpg scan_box=1267,1511,1617,1557 size=700x92
2026-12-02 08:39:26 UTC  CROP  P19 P19_c01.jpg scan_box=1266,1528,1684,1574 size=700x77
2026-12-02 08:39:27 UTC  CROP  P20 P20_c01.jpg scan_box=325,1580,714,1630 size=700x90
2026-12-02 08:39:27 UTC  CROP  P21 P21_c01.jpg scan_box=720,1578,819,1622 size=700x311
2026-12-02 08:39:27 UTC  CROP  P22 P22_c01.jpg scan_box=988,1580,1089,1620 size=700x277
2026-12-02 08:40:21 UTC  CROP  P23 P23_c01.jpg scan_box=320,1673,525,1735 size=700x212
2026-12-02 08:40:21 UTC  CROP  P24 P24_c01.jpg scan_box=1091,1688,1189,1741 size=700x379
2026-12-02 08:40:21 UTC  CROP  P25 P25_c01.jpg scan_box=235,1770,315,1820 size=700x438
2026-12-02 08:40:21 UTC  CROP  P26 P26_c01.jpg scan_box=319,1802,761,1871 size=700x109
2026-12-02 08:40:22 UTC  CROP  P27 P27_c01.jpg scan_box=336,1878,1089,1930 size=700x48
2026-12-02 08:40:22 UTC  CROP  P28 P28_c01.jpg scan_box=1195,1838,1621,1921 size=700x136
2026-12-02 08:40:22 UTC  CROP  P29 P29_c01.jpg scan_box=584,2004,650,2075 size=651x700
2026-12-02 08:40:22 UTC  CROP  P30 P30_c01.jpg scan_box=604,2030,699,2092 size=700x457
2026-12-02 08:40:22 UTC  CROP  P31 P31_c01.jpg scan_box=596,2009,794,2085 size=700x269
2026-12-02 08:40:22 UTC  CROP  P32 P32_c01.jpg scan_box=1280,2031,1506,2077 size=700x142
2026-12-02 08:40:23 UTC  CROP  P33 P33_c01.jpg scan_box=333,2093,1139,2147 size=700x47
2026-12-02 08:40:23 UTC  CROP  P35 P35_c01.jpg scan_box=240,2186,336,2243 size=700x416
2026-12-02 08:40:23 UTC  CROP  P36 P36_c01.jpg scan_box=474,2198,546,2242 size=700x428
2026-12-02 08:40:23 UTC  CROP  P37 P37_c01.jpg scan_box=1156,2188,1230,2238 size=700x473
2026-12-02 08:40:23 UTC  CROP  P38 P38_c01.jpg scan_box=710,2237,1029,2322 size=700x187
2026-12-02 08:42:00 UTC  READINGS  places=35 letters=68 seen_sha256=a238063a5a3814db813c2b440a7d701349fc5d156d10fa214d63adc3eb0d2571
2026-12-02 08:46:17 UTC  CROP  X01 X01_c01.jpg scan_box=870,1304,1060,1368 size=700x236 on=G05
2026-12-02 08:46:17 UTC  CROP  X02 X02_c01.jpg scan_box=1160,2192,1226,2236 size=700x467 on=G08
2026-12-02 08:48:40 UTC  APPLY  places=35 changed=21 page_sha256=47c773dacf509ade8635bcda269087ee66089bebb9d92f3b993bfd839d240fd5 answers_sha256=11e7447ae70ea8b4e720441454b78fa6d4d291e8bce882fd32a3f60f9403496a unknown_commands=0
2026-12-02 08:48:40 UTC  DONE  all conditions hold
2026-12-02 09:09:34 UTC  DONE  all conditions hold
```
