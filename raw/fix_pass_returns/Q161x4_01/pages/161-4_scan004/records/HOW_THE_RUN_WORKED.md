# How the run worked: Q161x4_01_161-4_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_01_161-4_004

Page: cote 161-4, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 6 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 26 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 21 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:41 UTC  PLACES  places=37 pictures=7 his=0 placed_by_map=54
2026-12-02 08:12:36 UTC  CROP  P04 P04_c01.jpg scan_box=395,172,553,247 size=700x332
2026-12-02 08:12:37 UTC  CROP  P07 P07_c01.jpg scan_box=1071,252,1248,331 size=700x312
2026-12-02 08:12:37 UTC  CROP  P08 P08_c01.jpg scan_box=1269,253,1538,331 size=700x203
2026-12-02 08:12:37 UTC  CROP  P09 P09_c01.jpg scan_box=171,359,287,449 size=700x543
2026-12-02 08:12:37 UTC  CROP  P10 P10_c01.jpg scan_box=1120,353,1406,433 size=700x196
2026-12-02 08:12:37 UTC  CROP  P11 P11_c01.jpg scan_box=189,474,343,547 size=700x332
2026-12-02 08:12:37 UTC  CROP  P12 P12_c01.jpg scan_box=201,531,425,718 size=700x584
2026-12-02 08:12:37 UTC  CROP  P13 P13_c01.jpg scan_box=506,510,827,593 size=700x181
2026-12-02 08:12:37 UTC  CROP  P14 P14_c01.jpg scan_box=505,657,785,832 size=700x438
2026-12-02 08:12:38 UTC  CROP  P18 P18_c01.jpg scan_box=225,837,560,914 size=700x161
2026-12-02 08:12:38 UTC  CROP  P21 P21_c01.jpg scan_box=1128,505,1326,625 size=700x424
2026-12-02 08:12:38 UTC  CROP  P24 P24_c01.jpg scan_box=932,980,1305,1103 size=700x231
2026-12-02 08:12:38 UTC  CROP  P25 P25_c01.jpg scan_box=1422,1027,1581,1112 size=700x374
2026-12-02 08:12:38 UTC  CROP  P26 P26_c01.jpg scan_box=61,1102,695,1191 size=700x98
2026-12-02 08:12:38 UTC  CROP  P27 P27_c01.jpg scan_box=671,1170,779,1249 size=700x512
2026-12-02 08:12:38 UTC  CROP  P30 P30_c01.jpg scan_box=378,1237,603,1320 size=700x258 on=G05
2026-12-02 08:12:39 UTC  CROP  P31 P31_c01.jpg scan_box=1011,1249,1220,1317 size=700x228
2026-12-02 08:12:39 UTC  CROP  P33 P33_c01.jpg scan_box=797,1320,1116,1455 size=700x296
2026-12-02 08:12:39 UTC  CROP  P34 P34_c01.jpg scan_box=351,1395,829,1468 size=700x107
2026-12-02 08:12:39 UTC  CROP  P35 P35_c01.jpg scan_box=279,1490,402,1572 size=700x467 on=G05
2026-12-02 08:12:39 UTC  CROP  P36 P36_c01.jpg scan_box=394,1490,944,1718 size=700x290
2026-12-02 08:12:39 UTC  CROP  P37 P37_c01.jpg scan_box=1247,1627,1463,1694 size=700x217
2026-12-02 08:12:39 UTC  CROP  P39 P39_c01.jpg scan_box=220,1679,367,1762 size=700x395
2026-12-02 08:12:40 UTC  CROP  P41 P41_c01.jpg scan_box=711,1709,1138,1781 size=700x118
2026-12-02 08:12:40 UTC  CROP  P42 P42_c01.jpg scan_box=351,1766,675,1837 size=700x153
2026-12-02 08:12:40 UTC  CROP  P44 P44_c01.jpg scan_box=1253,1828,1420,1888 size=700x251
2026-12-02 08:12:40 UTC  CROP  P45 P45_c01.jpg scan_box=1397,1828,1623,1899 size=700x220
2026-12-02 08:12:40 UTC  CROP  P47 P47_c01.jpg scan_box=464,1881,651,1950 size=700x258
2026-12-02 08:12:40 UTC  CROP  P48 P48_c01.jpg scan_box=778,1894,930,1955 size=700x281
2026-12-02 08:12:40 UTC  CROP  P49 P49_c01.jpg scan_box=276,1952,366,2021 size=700x537
2026-12-02 08:12:41 UTC  CROP  P51 P51_c01.jpg scan_box=741,1960,870,2028 size=700x369
2026-12-02 08:12:41 UTC  CROP  P52 P52_c01.jpg scan_box=1021,1971,1091,2026 size=700x550
2026-12-02 08:12:41 UTC  CROP  P55 P55_c01.jpg scan_box=1190,467,1652,611 size=700x218 on=G02
2026-12-02 08:12:41 UTC  CROP  P57 P57_c01.jpg scan_box=1113,668,1688,793 size=700x152 on=G02
2026-12-02 08:12:41 UTC  CROP  P57 P57_c02.jpg scan_box=1496,767,1727,1058 size=556x700 on=G03
2026-12-02 08:12:41 UTC  CROP  P57 P57_c03.jpg scan_box=1449,1030,1703,1322 size=609x700 on=G04
2026-12-02 08:12:42 UTC  CROP  P58 P58_c01.jpg scan_box=20,1620,361,1795 size=700x359 on=G06
2026-12-02 08:13:29 UTC  CROP  P34 P34_c02.jpg scan_box=354,1381,849,1488 size=700x151 on=G05
2026-12-02 08:13:29 UTC  CROP  X01 X01_c01.jpg scan_box=455,1324,642,1386 size=700x232 on=G04
2026-12-02 08:13:29 UTC  CROP  X02 X02_c01.jpg scan_box=1418,519,1721,662 size=700x330 on=G02
2026-12-02 08:13:29 UTC  CROP  P36 P36_c02.jpg scan_box=685,1622,935,1707 size=700x238
2026-12-02 08:13:30 UTC  CROP  P55 P55_c02.jpg scan_box=20,1603,334,1791 size=700x419 on=G06
2026-12-02 08:13:30 UTC  CROP  P58 P58_c02.jpg scan_box=1504,758,1718,918 size=700x523 on=G03
2026-12-02 08:14:46 UTC  READINGS  places=37 letters=71 seen_sha256=4085b49caa090f8a416c01a042fc4b19f8c6e3e4289f40d4e581487bded57347
2026-12-02 08:16:27 UTC  CROP  X02 X02_c02.jpg scan_box=1420,609,1661,705 size=700x279 on=G02
2026-12-02 08:16:27 UTC  CROP  P45 P45_c02.jpg scan_box=1261,1827,1640,1896 size=700x127 on=G06
2026-12-02 08:18:49 UTC  APPLY  places=37 changed=16 page_sha256=0df4f0c223f253861eb7a0835e2668abc72507ad0b0e6d70414a40b0723086b3 answers_sha256=51edf6639dfa8ee20769868dc731c8b97259280d0a4c2cbbecec54e613b19696 unknown_commands=0
2026-12-02 08:18:49 UTC  DONE  all conditions hold
2026-12-02 08:47:26 UTC  DONE  all conditions hold
```
