# How the run worked: Q131_02_131_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_02_131_014

Page: cote 131, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 9 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 6 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:01 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=41
2026-12-02 08:31:46 UTC  CROP  P02 P02_c01.jpg scan_box=371,298,867,402 size=700x147
2026-12-02 08:31:46 UTC  CROP  P03 P03_c01.jpg scan_box=1537,320,1663,391 size=700x394
2026-12-02 08:31:46 UTC  CROP  P04 P04_c01.jpg scan_box=253,397,311,453 size=700x676
2026-12-02 08:31:47 UTC  CROP  P05 P05_c01.jpg scan_box=747,668,1099,732 size=700x127
2026-12-02 08:31:47 UTC  CROP  P06 P06_c01.jpg scan_box=1296,666,1391,738 size=700x531
2026-12-02 08:31:47 UTC  CROP  P07 P07_c01.jpg scan_box=1542,667,1662,738 size=700x414
2026-12-02 08:31:47 UTC  CROP  P08 P08_c01.jpg scan_box=367,754,673,814 size=700x137
2026-12-02 08:31:47 UTC  CROP  P10 P10_c01.jpg scan_box=419,807,534,848 size=700x250
2026-12-02 08:31:47 UTC  CROP  P11 P11_c01.jpg scan_box=687,838,1046,895 size=700x111
2026-12-02 08:31:47 UTC  CROP  P12 P12_c01.jpg scan_box=315,1001,391,1066 size=700x599
2026-12-02 08:31:48 UTC  CROP  P14 P14_c01.jpg scan_box=516,1282,879,1351 size=700x133
2026-12-02 08:31:48 UTC  CROP  P15 P15_c01.jpg scan_box=1316,1211,1637,1318 size=700x233
2026-12-02 08:31:48 UTC  CROP  P16 P16_c01.jpg scan_box=1142,1177,1651,1268 size=700x125
2026-12-02 08:31:48 UTC  CROP  P17 P17_c01.jpg scan_box=1054,1318,1139,1384 size=700x544
2026-12-02 08:31:48 UTC  CROP  P20 P20_c01.jpg scan_box=1456,1347,1547,1410 size=700x485
2026-12-02 08:31:48 UTC  CROP  P21 P21_c01.jpg scan_box=545,1493,847,1569 size=700x176
2026-12-02 08:31:48 UTC  CROP  P22 P22_c01.jpg scan_box=864,1501,1110,1576 size=700x213
2026-12-02 08:31:49 UTC  CROP  P23 P23_c01.jpg scan_box=1112,1510,1558,1573 size=700x99
2026-12-02 08:31:49 UTC  CROP  P24 P24_c01.jpg scan_box=1094,1448,1642,1514 size=700x84
2026-12-02 08:31:49 UTC  CROP  P25 P25_c01.jpg scan_box=1033,1568,1268,1646 size=700x232
2026-12-02 08:31:49 UTC  CROP  P26 P26_c01.jpg scan_box=483,1694,675,1759 size=700x237
2026-12-02 08:31:49 UTC  CROP  P27 P27_c01.jpg scan_box=706,1699,860,1758 size=700x268
2026-12-02 08:31:49 UTC  CROP  P28 P28_c01.jpg scan_box=972,1676,1504,1754 size=700x103
2026-12-02 08:31:49 UTC  CROP  P29 P29_c01.jpg scan_box=1063,1651,1675,1716 size=700x74
2026-12-02 08:31:50 UTC  CROP  P30 P30_c01.jpg scan_box=804,1761,1143,1827 size=700x136
2026-12-02 08:31:50 UTC  CROP  P31 P31_c01.jpg scan_box=1116,1827,1387,1894 size=700x173
2026-12-02 08:31:50 UTC  CROP  P32 P32_c01.jpg scan_box=104,1844,472,1917 size=700x139
2026-12-02 08:31:50 UTC  CROP  P33 P33_c01.jpg scan_box=706,1994,849,2056 size=700x303
2026-12-02 08:31:50 UTC  CROP  P34 P34_c01.jpg scan_box=999,1979,1130,2050 size=700x379
2026-12-02 08:31:50 UTC  CROP  P36 P36_c01.jpg scan_box=510,2041,631,2105 size=700x370
2026-12-02 08:31:51 UTC  CROP  P37 P37_c01.jpg scan_box=746,2036,859,2083 size=700x291
2026-12-02 08:31:51 UTC  CROP  P39 P39_c01.jpg scan_box=1143,2038,1453,2087 size=700x111
2026-12-02 08:31:51 UTC  CROP  P41 P41_c01.jpg scan_box=1310,2078,1453,2123 size=700x220
2026-12-02 08:31:51 UTC  CROP  P42 P42_c01.jpg scan_box=15,875,579,1339 size=700x576 on=page.jpg
2026-12-02 08:31:51 UTC  CROP  P43 P43_c01.jpg scan_box=30,1308,453,1830 size=567x700 on=page.jpg
2026-12-02 08:31:51 UTC  CROP  P44 P44_c01.jpg scan_box=22,1788,533,2074 size=700x392 on=page.jpg
2026-12-02 08:33:21 UTC  CROP  P32 P32_c02.jpg scan_box=1130,1915,1436,1974 size=700x135 on=G06
2026-12-02 08:34:20 UTC  READINGS  places=37 letters=74 seen_sha256=39f948eb6578e5447929da19def1f9192f08aca8a543b5880fe780be671ecc33
2026-12-02 08:36:27 UTC  CROP  P42 P42_c02.jpg scan_box=94,1968,371,2031 size=700x159 on=G06
2026-12-02 08:36:28 UTC  CROP  P43 P43_c02.jpg scan_box=255,936,678,1225 size=700x478 on=page.jpg
2026-12-02 08:36:28 UTC  CROP  X01 X01_c01.jpg scan_box=961,1753,1250,1826 size=700x177 on=G05
2026-12-02 08:38:56 UTC  APPLY  places=37 changed=25 page_sha256=d1fdc1422633ef7ed72e2a1e4d896240142027ddba4da281b0c2336373b195c6 answers_sha256=ca53722425a0c0d2cbd98bb6faa0fb6fdf1cba00c39f40a5aa47229887dc07f1 unknown_commands=0
2026-12-02 08:38:56 UTC  DONE  all conditions hold
2026-12-02 09:00:14 UTC  APPLY  places=37 changed=25 page_sha256=6645f84a1e092c9039813984ed6e8749dd2d6af5ea0c58a2defd2f434b9f167e answers_sha256=b83b75eeb7bc87fb4d6603622a99e656411299ff39ab9f1baa3af545a5800077 unknown_commands=0
2026-12-02 09:00:15 UTC  DONE  all conditions hold
2026-12-02 09:01:54 UTC  APPLY  places=37 changed=25 page_sha256=6645f84a1e092c9039813984ed6e8749dd2d6af5ea0c58a2defd2f434b9f167e answers_sha256=2793e1ce2930fe74f4c055b7f1f3d286677a012bcbdac7b154fbd9d29d4773fe unknown_commands=0
2026-12-02 09:01:54 UTC  DONE  all conditions hold
2026-12-02 09:05:02 UTC  DONE  all conditions hold
```
