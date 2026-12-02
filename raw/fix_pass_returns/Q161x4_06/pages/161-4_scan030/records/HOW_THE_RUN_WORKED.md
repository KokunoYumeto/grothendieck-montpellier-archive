# How the run worked: Q161x4_06_161-4_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_06_161-4_030

Page: cote 161-4, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 08:58:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 23 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:06 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=56
2026-12-02 08:23:19 UTC  CROP  P02 P02_c01.jpg scan_box=1008,154,1116,212 size=700x376
2026-12-02 08:23:19 UTC  CROP  P07 P07_c01.jpg scan_box=1522,295,1620,358 size=700x450
2026-12-02 08:23:19 UTC  CROP  P08 P08_c01.jpg scan_box=1612,297,1719,374 size=700x504
2026-12-02 08:23:19 UTC  CROP  P09 P09_c01.jpg scan_box=396,449,530,514 size=700x340
2026-12-02 08:23:19 UTC  CROP  P10 P10_c01.jpg scan_box=435,473,510,517 size=700x411
2026-12-02 08:23:20 UTC  CROP  P11 P11_c01.jpg scan_box=617,471,719,514 size=700x295
2026-12-02 08:23:20 UTC  CROP  P12 P12_c01.jpg scan_box=931,435,1105,520 size=700x342
2026-12-02 08:23:20 UTC  CROP  P14 P14_c01.jpg scan_box=480,541,551,591 size=700x493
2026-12-02 08:23:20 UTC  CROP  P19 P19_c01.jpg scan_box=1230,669,1308,716 size=700x422
2026-12-02 08:23:21 UTC  CROP  P21 P21_c01.jpg scan_box=229,746,476,808 size=700x176
2026-12-02 08:23:21 UTC  CROP  P22 P22_c01.jpg scan_box=1380,751,1455,797 size=700x429
2026-12-02 08:23:21 UTC  CROP  P24 P24_c01.jpg scan_box=245,877,522,949 size=700x182
2026-12-02 08:23:21 UTC  CROP  P27 P27_c01.jpg scan_box=918,962,1083,1030 size=700x288
2026-12-02 08:23:21 UTC  CROP  P28 P28_c01.jpg scan_box=232,1055,594,1131 size=700x147
2026-12-02 08:23:22 UTC  CROP  P29 P29_c01.jpg scan_box=797,1032,1031,1119 size=700x260
2026-12-02 08:23:22 UTC  CROP  P33 P33_c01.jpg scan_box=303,1290,696,1384 size=700x167
2026-12-02 08:23:22 UTC  CROP  P33 P33_c02.jpg scan_box=975,1278,1477,1379 size=700x141
2026-12-02 08:23:22 UTC  CROP  P35 P35_c01.jpg scan_box=1160,1356,1312,1427 size=700x327
2026-12-02 08:23:22 UTC  CROP  P38 P38_c01.jpg scan_box=1285,1601,1351,1674 size=633x700
2026-12-02 08:23:22 UTC  CROP  P39 P39_c01.jpg scan_box=1660,1586,1720,1656 size=600x700
2026-12-02 08:23:23 UTC  CROP  P40 P40_c01.jpg scan_box=615,1671,902,1760 size=700x217
2026-12-02 08:23:23 UTC  CROP  P43 P43_c01.jpg scan_box=340,1759,516,1817 size=700x231
2026-12-02 08:23:23 UTC  CROP  P44 P44_c01.jpg scan_box=1340,1734,1609,1803 size=700x180
2026-12-02 08:23:23 UTC  CROP  P45 P45_c01.jpg scan_box=710,1777,1302,1842 size=700x77
2026-12-02 08:23:23 UTC  CROP  P47 P47_c01.jpg scan_box=692,1821,831,1878 size=700x287
2026-12-02 08:23:24 UTC  CROP  P48 P48_c01.jpg scan_box=857,1818,1047,1885 size=700x247
2026-12-02 08:23:24 UTC  CROP  P49 P49_c01.jpg scan_box=521,1858,973,1914 size=700x87
2026-12-02 08:23:24 UTC  CROP  P50 P50_c01.jpg scan_box=569,1984,682,2058 size=700x458
2026-12-02 08:23:24 UTC  CROP  P52 P52_c01.jpg scan_box=815,2017,1248,2087 size=700x113
2026-12-02 08:23:24 UTC  CROP  P52 P52_c02.jpg scan_box=1229,2013,1657,2075 size=700x101
2026-12-02 08:23:25 UTC  CROP  P53 P53_c01.jpg scan_box=1124,2066,1244,2134 size=700x397
2026-12-02 08:25:47 UTC  CROP  P57 P57_c01.jpg scan_box=1120,1875,1482,2044 size=700x327 on=G06
2026-12-02 08:25:47 UTC  CROP  P57 P57_c02.jpg scan_box=1467,1874,1708,2017 size=700x415 on=G06
2026-12-02 08:25:47 UTC  CROP  P58 P58_c01.jpg scan_box=41,2011,358,2169 size=700x349 on=G06
2026-12-02 08:25:48 UTC  CROP  X01 X01_c01.jpg scan_box=1137,1191,1290,1261 size=700x320 on=G03
2026-12-02 08:27:13 UTC  READINGS  places=33 letters=64 seen_sha256=bd2c7408593db4cee42c104479dcf6e157404b7a426e9ba8d504bd5f09d894da
2026-12-02 08:30:36 UTC  CROP  X01 X01_c02.jpg scan_box=830,1129,1113,1205 size=700x188 on=G03
2026-12-02 08:35:09 UTC  APPLY  places=33 changed=8 page_sha256=c9581b0a5f6ca4179696a44f6213199d37305e0d856c1bc1db1b43f8c0d1c6a1 answers_sha256=90b0b800ecd865f18e874ce63e0bdc9c646f2315592995d4fdb102fc3a007f48 unknown_commands=0
2026-12-02 08:35:09 UTC  DONE  all conditions hold
2026-12-02 08:57:46 UTC  DONE  all conditions hold
2026-12-02 08:58:23 UTC  DONE  all conditions hold
```
