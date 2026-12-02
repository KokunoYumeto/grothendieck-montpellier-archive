# How the run worked: Q80_04_80_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_04_80_029

Page: cote 80, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 24 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:54 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=41
2026-12-02 08:52:35 UTC  CROP  P01 P01_c01.jpg scan_box=800,44,899,158 size=608x700
2026-12-02 08:52:35 UTC  CROP  P02 P02_c01.jpg scan_box=345,168,431,261 size=647x700
2026-12-02 08:52:35 UTC  CROP  P03 P03_c01.jpg scan_box=961,165,1411,263 size=700x152
2026-12-02 08:52:36 UTC  CROP  P04 P04_c01.jpg scan_box=1432,163,1570,234 size=700x360
2026-12-02 08:52:36 UTC  CROP  P07 P07_c01.jpg scan_box=229,518,549,604 size=700x188
2026-12-02 08:52:37 UTC  CROP  P09 P09_c01.jpg scan_box=1319,434,1456,509 size=700x383
2026-12-02 08:52:37 UTC  CROP  P10 P10_c01.jpg scan_box=241,623,318,714 size=592x700
2026-12-02 08:52:37 UTC  CROP  P11 P11_c01.jpg scan_box=345,618,416,708 size=552x700
2026-12-02 08:52:38 UTC  CROP  P12 P12_c01.jpg scan_box=461,611,541,701 size=622x700
2026-12-02 08:52:38 UTC  CROP  P13 P13_c01.jpg scan_box=828,569,957,660 size=700x494
2026-12-02 08:52:39 UTC  CROP  P14 P14_c01.jpg scan_box=995,533,1217,628 size=700x300
2026-12-02 08:52:39 UTC  CROP  P15 P15_c01.jpg scan_box=1266,521,1346,602 size=691x700
2026-12-02 08:52:39 UTC  CROP  P16 P16_c01.jpg scan_box=1374,506,1451,592 size=627x700
2026-12-02 08:52:40 UTC  CROP  P17 P17_c01.jpg scan_box=1548,485,1646,575 size=700x643
2026-12-02 08:52:40 UTC  CROP  P18 P18_c01.jpg scan_box=239,726,328,802 size=700x598
2026-12-02 08:52:41 UTC  CROP  P19 P19_c01.jpg scan_box=649,634,923,740 size=700x271
2026-12-02 08:52:41 UTC  CROP  P21 P21_c01.jpg scan_box=918,643,1135,765 size=700x394
2026-12-02 08:52:41 UTC  CROP  P22 P22_c01.jpg scan_box=1288,605,1522,707 size=700x305
2026-12-02 08:52:42 UTC  CROP  P24 P24_c01.jpg scan_box=1406,712,1584,805 size=700x366
2026-12-02 08:52:42 UTC  CROP  P25 P25_c01.jpg scan_box=300,893,399,980 size=700x615
2026-12-02 08:52:43 UTC  CROP  P26 P26_c01.jpg scan_box=450,890,569,976 size=700x506
2026-12-02 08:52:43 UTC  CROP  P28 P28_c01.jpg scan_box=1097,778,1498,934 size=700x272
2026-12-02 08:52:44 UTC  CROP  P30 P30_c01.jpg scan_box=835,985,985,1092 size=700x499
2026-12-02 08:52:44 UTC  CROP  P32 P32_c01.jpg scan_box=981,992,1216,1106 size=700x340
2026-12-02 08:52:45 UTC  CROP  P33 P33_c01.jpg scan_box=1217,1028,1331,1142 size=700x700
2026-12-02 08:52:45 UTC  CROP  P34 P34_c01.jpg scan_box=1371,1020,1618,1129 size=700x309
2026-12-02 08:52:45 UTC  CROP  P35 P35_c01.jpg scan_box=512,1184,616,1269 size=700x572
2026-12-02 08:52:46 UTC  CROP  P36 P36_c01.jpg scan_box=511,1265,620,1353 size=700x565
2026-12-02 08:52:46 UTC  CROP  P37 P37_c01.jpg scan_box=779,1222,900,1312 size=700x521
2026-12-02 08:52:47 UTC  CROP  P38 P38_c01.jpg scan_box=555,1613,1010,1750 size=700x211
2026-12-02 08:52:47 UTC  CROP  P38 P38_c02.jpg scan_box=786,1729,949,1845 size=700x498
2026-12-02 08:52:48 UTC  CROP  P38 P38_c03.jpg scan_box=1192,1606,1511,1732 size=700x276
2026-12-02 08:52:48 UTC  CROP  P39 P39_c01.jpg scan_box=1178,1861,1348,1946 size=700x350
2026-12-02 08:52:48 UTC  CROP  P45 P45_c01.jpg scan_box=35,1540,235,1799 size=541x700
2026-12-02 08:55:09 UTC  READINGS  places=33 letters=65 seen_sha256=a0e13ae6cac146450b96ce49addafbadd9ad235a583b8380f70f4c25b3f1372a
2026-12-02 08:58:13 UTC  CROP  P45 P45_c02.jpg scan_box=414,1729,920,1850 size=700x167 on=G04
2026-12-02 08:58:14 UTC  CROP  P04 P04_c02.jpg scan_box=1054,1637,1189,1725 size=700x456 on=G04
2026-12-02 08:59:28 UTC  CROP  X01 X01_c01.jpg scan_box=1452,1452,1605,1551 size=700x453 on=G04
2026-12-02 09:01:44 UTC  APPLY  places=33 changed=9 page_sha256=3505f993839c9f1891fdea1536b0a945956c7f26950d7bea6cbe434363ffdb85 answers_sha256=4caa9fc96ce4acc6f7ec79898570519667a5a43e058fe6b302d65fad60a9642d unknown_commands=0
2026-12-02 09:01:44 UTC  DONE  all conditions hold
2026-12-02 09:03:59 UTC  APPLY  places=33 changed=9 page_sha256=3505f993839c9f1891fdea1536b0a945956c7f26950d7bea6cbe434363ffdb85 answers_sha256=bb4991cbb7b3e594530dfa10dcf9a570bd0483fc8af0cff8f587a95ae958ddc7 unknown_commands=0
2026-12-02 09:03:59 UTC  DONE  all conditions hold
2026-12-02 09:05:48 UTC  DONE  all conditions hold
```
