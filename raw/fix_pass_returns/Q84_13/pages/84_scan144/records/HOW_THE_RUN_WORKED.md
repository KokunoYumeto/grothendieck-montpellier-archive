# How the run worked: Q84_13_84_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_13_84_144

Page: cote 84, scan 144. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PLAIN | 3 |
| SENSE | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:02:53 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=24
2026-12-02 12:04:31 UTC  CROP  P01 P01_c01.jpg scan_box=512,57,616,170 size=644x700
2026-12-02 12:04:32 UTC  CROP  P02 P02_c01.jpg scan_box=865,71,1034,153 size=700x340
2026-12-02 12:04:32 UTC  CROP  P03 P03_c01.jpg scan_box=1027,79,1165,152 size=700x370
2026-12-02 12:04:32 UTC  CROP  P04 P04_c01.jpg scan_box=1228,72,1559,151 size=700x167
2026-12-02 12:04:32 UTC  CROP  P05 P05_c01.jpg scan_box=1294,130,1577,236 size=700x262
2026-12-02 12:04:33 UTC  CROP  P09 P09_c01.jpg scan_box=675,286,925,360 size=700x207
2026-12-02 12:04:33 UTC  CROP  P10 P10_c01.jpg scan_box=1033,254,1368,339 size=700x178
2026-12-02 12:04:33 UTC  CROP  P12 P12_c01.jpg scan_box=257,432,440,565 size=700x509
2026-12-02 12:04:33 UTC  CROP  P13 P13_c01.jpg scan_box=255,644,467,703 size=700x195
2026-12-02 12:04:33 UTC  CROP  P13 P13_c02.jpg scan_box=833,565,1191,748 size=700x358
2026-12-02 12:04:34 UTC  CROP  P14 P14_c01.jpg scan_box=796,859,1205,969 size=700x188
2026-12-02 12:04:34 UTC  CROP  P15 P15_c01.jpg scan_box=908,989,1067,1065 size=700x335
2026-12-02 12:04:34 UTC  CROP  P16 P16_c01.jpg scan_box=434,1151,589,1237 size=700x388
2026-12-02 12:04:34 UTC  CROP  P17 P17_c01.jpg scan_box=637,1096,860,1200 size=700x326
2026-12-02 12:04:35 UTC  CROP  P18 P18_c01.jpg scan_box=1197,1161,1513,1267 size=700x235
2026-12-02 12:04:35 UTC  CROP  P19 P19_c01.jpg scan_box=286,1223,635,1337 size=700x229
2026-12-02 12:04:35 UTC  CROP  P20 P20_c01.jpg scan_box=1140,1342,1394,1490 size=700x408
2026-12-02 12:04:36 UTC  CROP  P20 P20_c02.jpg scan_box=1264,1561,1500,1680 size=700x353
2026-12-02 12:04:36 UTC  CROP  P21 P21_c01.jpg scan_box=467,1507,774,1715 size=700x474
2026-12-02 12:04:36 UTC  CROP  P22 P22_c01.jpg scan_box=86,1779,343,1969 size=700x518 on=G04
2026-12-02 12:04:36 UTC  CROP  P23 P23_c01.jpg scan_box=920,1718,1066,1840 size=700x585
2026-12-02 12:04:37 UTC  CROP  P24 P24_c01.jpg scan_box=1033,1858,1418,1950 size=700x167
2026-12-02 12:04:37 UTC  CROP  P25 P25_c01.jpg scan_box=933,1927,1450,2033 size=700x144
2026-12-02 12:04:37 UTC  CROP  P26 P26_c01.jpg scan_box=75,2028,243,2167 size=700x579
2026-12-02 12:04:37 UTC  CROP  P27 P27_c01.jpg scan_box=306,1971,611,2102 size=700x301
2026-12-02 12:04:38 UTC  CROP  P28 P28_c01.jpg scan_box=584,1854,760,1950 size=700x382
2026-12-02 12:04:38 UTC  CROP  P29 P29_c01.jpg scan_box=568,1941,710,2060 size=700x587
2026-12-02 12:04:38 UTC  CROP  P30 P30_c01.jpg scan_box=332,2087,760,2187 size=700x164
2026-12-02 12:04:38 UTC  CROP  P31 P31_c01.jpg scan_box=338,2155,800,2272 size=700x177
2026-12-02 12:04:39 UTC  CROP  P32 P32_c01.jpg scan_box=967,2065,1345,2156 size=700x169
2026-12-02 12:04:39 UTC  CROP  P33 P33_c01.jpg scan_box=970,2162,1457,2272 size=700x158
2026-12-02 12:05:20 UTC  CROP  P14 P14_c02.jpg scan_box=231,724,625,873 size=700x265
2026-12-02 12:05:20 UTC  CROP  P15 P15_c02.jpg scan_box=491,985,787,1107 size=700x289
2026-12-02 12:05:21 UTC  CROP  P17 P17_c02.jpg scan_box=791,1222,901,1343 size=636x700
2026-12-02 12:05:21 UTC  CROP  P23 P23_c02.jpg scan_box=1071,1734,1594,1872 size=700x185
2026-12-02 12:06:52 UTC  READINGS  places=29 letters=57 seen_sha256=a79096e45333b25f75dd4081f3b4cfbc65d0aa0df8877ba4405b941342c4290e
2026-12-02 12:09:49 UTC  CROP  P21 P21_c02.jpg scan_box=1370,1552,1502,1670 size=700x626
2026-12-02 12:09:49 UTC  CROP  P29 P29_c02.jpg scan_box=624,1868,733,1950 size=700x527
2026-12-02 12:09:49 UTC  CROP  X01 X01_c01.jpg scan_box=121,306,228,391 size=700x556 on=G01
2026-12-02 12:13:17 UTC  APPLY  places=29 changed=17 page_sha256=f0c9a2b220b0f1cdcfbd1f75352068ad0a640c488f5b9b153d3cb35ec21c733c answers_sha256=08b53c067be18f79807c8dfc3afd881aaa07544fd0e2705d1ee4ba9c533cc4bd unknown_commands=0
2026-12-02 12:13:17 UTC  DONE  all conditions hold
2026-12-02 12:15:41 UTC  APPLY  places=29 changed=17 page_sha256=f0c9a2b220b0f1cdcfbd1f75352068ad0a640c488f5b9b153d3cb35ec21c733c answers_sha256=08b53c067be18f79807c8dfc3afd881aaa07544fd0e2705d1ee4ba9c533cc4bd unknown_commands=0
2026-12-02 12:15:41 UTC  DONE  all conditions hold
2026-12-02 12:16:24 UTC  DONE  all conditions hold
```
