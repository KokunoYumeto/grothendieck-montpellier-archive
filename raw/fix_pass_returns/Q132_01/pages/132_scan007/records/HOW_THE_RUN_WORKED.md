# How the run worked: Q132_01_132_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_01_132_007

Page: cote 132, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:49 UTC  PLACES  places=35 pictures=6 his=0 placed_by_map=49
2026-12-02 12:01:01 UTC  CROP  P04 P04_c01.jpg scan_box=1432,27,1604,118 size=700x370
2026-12-02 12:01:01 UTC  CROP  P05 P05_c01.jpg scan_box=278,123,694,213 size=700x151
2026-12-02 12:01:01 UTC  CROP  P08 P08_c01.jpg scan_box=355,333,936,421 size=700x106
2026-12-02 12:01:01 UTC  CROP  P09 P09_c01.jpg scan_box=975,346,1074,411 size=700x460
2026-12-02 12:01:02 UTC  CROP  P10 P10_c01.jpg scan_box=496,418,780,484 size=700x163
2026-12-02 12:01:02 UTC  CROP  P11 P11_c01.jpg scan_box=497,477,576,533 size=700x496
2026-12-02 12:01:02 UTC  CROP  P16 P16_c01.jpg scan_box=734,625,844,724 size=700x630
2026-12-02 12:01:03 UTC  CROP  P16 P16_c02.jpg scan_box=1302,628,1486,728 size=700x380
2026-12-02 12:01:03 UTC  CROP  P17 P17_c01.jpg scan_box=701,737,1109,830 size=700x160
2026-12-02 12:01:03 UTC  CROP  P19 P19_c01.jpg scan_box=791,822,1116,911 size=700x192
2026-12-02 12:01:03 UTC  CROP  P20 P20_c01.jpg scan_box=1380,818,1561,910 size=700x356
2026-12-02 12:01:03 UTC  CROP  P21 P21_c01.jpg scan_box=275,1027,357,1116 size=645x700
2026-12-02 12:01:04 UTC  CROP  P22 P22_c01.jpg scan_box=918,970,1202,1064 size=700x232
2026-12-02 12:01:04 UTC  CROP  P23 P23_c01.jpg scan_box=783,1062,879,1146 size=700x612
2026-12-02 12:01:04 UTC  CROP  P24 P24_c01.jpg scan_box=906,1050,1509,1138 size=700x102
2026-12-02 12:01:04 UTC  CROP  P26 P26_c01.jpg scan_box=1014,1182,1206,1294 size=700x408
2026-12-02 12:01:04 UTC  CROP  P27 P27_c01.jpg scan_box=272,1323,489,1412 size=700x287
2026-12-02 12:01:04 UTC  CROP  P28 P28_c01.jpg scan_box=1166,1303,1269,1388 size=700x578
2026-12-02 12:01:58 UTC  CROP  P29 P29_c01.jpg scan_box=504,1491,812,1578 size=700x198
2026-12-02 12:01:59 UTC  CROP  P29 P29_c02.jpg scan_box=1290,1480,1495,1576 size=700x328
2026-12-02 12:01:59 UTC  CROP  P30 P30_c01.jpg scan_box=277,1578,369,1663 size=700x647
2026-12-02 12:01:59 UTC  CROP  P31 P31_c01.jpg scan_box=1045,1558,1315,1647 size=700x231
2026-12-02 12:01:59 UTC  CROP  P33 P33_c01.jpg scan_box=1195,1661,1338,1745 size=700x411
2026-12-02 12:02:00 UTC  CROP  P34 P34_c01.jpg scan_box=392,1748,554,1830 size=700x354
2026-12-02 12:02:00 UTC  CROP  P35 P35_c01.jpg scan_box=575,1731,901,1818 size=700x187
2026-12-02 12:02:00 UTC  CROP  P36 P36_c01.jpg scan_box=394,1813,521,1898 size=700x469
2026-12-02 12:02:00 UTC  CROP  P37 P37_c01.jpg scan_box=785,1803,918,1880 size=700x405
2026-12-02 12:02:01 UTC  CROP  P38 P38_c01.jpg scan_box=1209,1799,1365,1879 size=700x359
2026-12-02 12:02:01 UTC  CROP  P39 P39_c01.jpg scan_box=790,1872,876,1939 size=700x545
2026-12-02 12:02:01 UTC  CROP  P41 P41_c01.jpg scan_box=408,1986,489,2066 size=700x691
2026-12-02 12:02:01 UTC  CROP  P42 P42_c01.jpg scan_box=1097,1953,1191,2041 size=700x655
2026-12-02 12:02:01 UTC  CROP  P43 P43_c01.jpg scan_box=1277,2026,1349,2109 size=607x700
2026-12-02 12:02:02 UTC  CROP  P44 P44_c01.jpg scan_box=1397,2026,1470,2124 size=521x700
2026-12-02 12:02:02 UTC  CROP  P45 P45_c01.jpg scan_box=1356,2104,1471,2187 size=700x505
2026-12-02 12:02:02 UTC  CROP  P47 P47_c01.jpg scan_box=605,2223,877,2306 size=700x214
2026-12-02 12:02:02 UTC  CROP  P48 P48_c01.jpg scan_box=1316,2215,1461,2302 size=700x420
2026-12-02 12:02:02 UTC  CROP  P49 P49_c01.jpg scan_box=869,2286,952,2339 size=700x447
2026-12-02 12:03:37 UTC  READINGS  places=35 letters=68 seen_sha256=8db2a80348b66b8d80b2834db9f4e9f432422bf7305d5d2855183a22a7454c5a
2026-12-02 12:06:03 UTC  CROP  P16 P16_c03.jpg scan_box=1386,675,1486,742 size=700x469
2026-12-02 12:06:03 UTC  CROP  P35 P35_c02.jpg scan_box=582,1748,642,1806 size=700x677
2026-12-02 12:06:03 UTC  CROP  P38 P38_c02.jpg scan_box=1263,1809,1346,1869 size=700x506
2026-12-02 12:09:59 UTC  APPLY  places=35 changed=16 page_sha256=f7d44c952061d513bc7e124aca6b99a814057fb9d28b731b0560e3dd850412ae answers_sha256=8a0f756bf77771198a958e2fe09652b5a7599d69533f7a92ad0b279e0f1ebe26 unknown_commands=0
2026-12-02 12:09:59 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:10:19 UTC  CROP  X01 X01_c01.jpg scan_box=288,2057,504,2335 size=544x700 on=G06
2026-12-02 12:10:59 UTC  APPLY  places=35 changed=16 page_sha256=f7d44c952061d513bc7e124aca6b99a814057fb9d28b731b0560e3dd850412ae answers_sha256=8a0f756bf77771198a958e2fe09652b5a7599d69533f7a92ad0b279e0f1ebe26 unknown_commands=0
2026-12-02 12:10:59 UTC  DONE  all conditions hold
2026-12-02 12:13:14 UTC  DONE  all conditions hold
```
