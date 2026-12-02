# How the run worked: Q100_04_100_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_04_100_017

Page: cote 100, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:53 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=27
2026-12-02 09:26:13 UTC  CROP  P03 P03_c01.jpg scan_box=794,51,1119,119 size=700x146
2026-12-02 09:26:13 UTC  CROP  P05 P05_c01.jpg scan_box=240,231,594,315 size=700x166
2026-12-02 09:26:14 UTC  CROP  P08 P08_c01.jpg scan_box=917,412,1263,509 size=700x196
2026-12-02 09:26:14 UTC  CROP  P09 P09_c01.jpg scan_box=448,511,962,689 size=700x242
2026-12-02 09:26:14 UTC  CROP  P10 P10_c01.jpg scan_box=256,994,464,1119 size=700x421
2026-12-02 09:26:14 UTC  CROP  P11 P11_c01.jpg scan_box=587,1063,879,1187 size=700x297
2026-12-02 09:26:14 UTC  CROP  P12 P12_c01.jpg scan_box=910,1066,1004,1137 size=700x529
2026-12-02 09:26:15 UTC  CROP  P13 P13_c01.jpg scan_box=1087,1167,1645,1297 size=700x163
2026-12-02 09:26:15 UTC  CROP  P14 P14_c01.jpg scan_box=1307,1207,1620,1297 size=700x201
2026-12-02 09:26:15 UTC  CROP  P16 P16_c01.jpg scan_box=1265,1404,1499,1513 size=700x326
2026-12-02 09:26:15 UTC  CROP  P17 P17_c01.jpg scan_box=427,1595,724,1684 size=700x210
2026-12-02 09:26:15 UTC  CROP  P18 P18_c01.jpg scan_box=840,1706,1648,1867 size=700x139
2026-12-02 09:26:15 UTC  CROP  P19 P19_c01.jpg scan_box=1379,1788,1663,1882 size=700x232
2026-12-02 09:26:16 UTC  CROP  P20 P20_c01.jpg scan_box=746,1904,1264,2009 size=700x142
2026-12-02 09:26:16 UTC  CROP  P21 P21_c01.jpg scan_box=1337,1863,1449,1937 size=700x462
2026-12-02 09:26:16 UTC  CROP  P23 P23_c01.jpg scan_box=1118,1927,1574,2021 size=700x144
2026-12-02 09:26:16 UTC  CROP  P25 P25_c01.jpg scan_box=591,2023,890,2118 size=700x222
2026-12-02 09:26:16 UTC  CROP  P26 P26_c01.jpg scan_box=1269,2002,1485,2077 size=700x243
2026-12-02 09:26:16 UTC  CROP  P27 P27_c01.jpg scan_box=1490,2041,1630,2117 size=700x380
2026-12-02 09:26:16 UTC  CROP  P29 P29_c01.jpg scan_box=7,973,277,1179 size=700x534 on=page.jpg
2026-12-02 09:26:17 UTC  CROP  P30 P30_c01.jpg scan_box=3,1152,277,1274 size=700x312 on=page.jpg
2026-12-02 09:27:42 UTC  CROP  P18 P18_c02.jpg scan_box=1105,1719,1468,1786 size=700x129
2026-12-02 09:27:42 UTC  CROP  P20 P20_c02.jpg scan_box=992,1894,1247,1988 size=700x258
2026-12-02 09:27:42 UTC  CROP  P23 P23_c02.jpg scan_box=1111,1931,1291,2019 size=700x342
2026-12-02 09:27:42 UTC  CROP  P06 P06_c01.jpg scan_box=743,319,908,407 size=700x373
2026-12-02 09:28:30 UTC  READINGS  places=25 letters=48 seen_sha256=b893a48125ca81efc65172dc84b66c9324f35af71103bfbdc7038d8387dc1801
2026-12-02 09:29:48 UTC  CROP  P09 P09_c02.jpg scan_box=580,530,726,595 size=700x312
2026-12-02 09:29:48 UTC  CROP  X01 X01_c01.jpg scan_box=290,1349,736,1471 size=700x191 on=G03
2026-12-02 09:29:48 UTC  CROP  P25 P25_c02.jpg scan_box=588,2033,950,2114 size=700x157
2026-12-02 09:34:01 UTC  APPLY  places=25 changed=13 page_sha256=52741923dfe15f02f898b116f9f0e5440c48a220dbea47641ce4060710779876 answers_sha256=22131c2b52a9cd262e4ab0af12f1589b977ab5ea380adc0ea4e86cc0aa9ca534 unknown_commands=3
2026-12-02 09:34:01 UTC  DONE  all conditions hold
2026-12-02 09:35:19 UTC  APPLY  places=25 changed=13 page_sha256=dfbf62a5c6460c5afae5525182108651f4a6ba00f2cbc530c0b045936c3e5184 answers_sha256=b7cfbc7122a24a87cef614ef09d12ab8c938f0d4acb293e8106a5318951280a8 unknown_commands=2
2026-12-02 09:35:19 UTC  DONE  all conditions hold
2026-12-02 09:55:35 UTC  CROP  P22 P22_c01.jpg scan_box=984,1952,1095,2032 size=700x505 on=G03
2026-12-02 09:57:33 UTC  APPLY  places=25 changed=15 page_sha256=8cb14f3d354c031e89121efeb97facf0fe8419b919e098da7be46545175c60c6 answers_sha256=0e4cd9025871ab99a6cd45037693f0903f1ecf0a7397ba319584f8b7907c9604 unknown_commands=2
2026-12-02 09:57:33 UTC  DONE  all conditions hold
2026-12-02 10:00:45 UTC  DONE  all conditions hold
```
