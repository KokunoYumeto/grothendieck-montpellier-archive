# How the run worked: P78_04_78_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_04_78_021

Page: cote 78, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 21 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G02 x0.87)).

## The log

```
2026-12-02 08:09:14 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=33
2026-12-02 08:10:41 UTC  CROP  P01 P01_c01.jpg scan_box=971,83,1063,138 size=700x418
2026-12-02 08:10:41 UTC  CROP  P04 P04_c01.jpg scan_box=266,378,378,434 size=700x350
2026-12-02 08:10:42 UTC  CROP  P05 P05_c01.jpg scan_box=963,357,1071,430 size=700x473
2026-12-02 08:10:42 UTC  CROP  P06 P06_c01.jpg scan_box=1417,345,1672,429 size=700x231
2026-12-02 08:10:42 UTC  CROP  P07 P07_c01.jpg scan_box=270,461,566,538 size=700x182
2026-12-02 08:10:42 UTC  CROP  P08 P08_c01.jpg scan_box=644,403,1186,564 size=700x208
2026-12-02 08:10:42 UTC  CROP  P08 P08_c02.jpg scan_box=1169,394,1669,564 size=700x238
2026-12-02 08:10:43 UTC  CROP  P09 P09_c01.jpg scan_box=880,594,1048,687 size=700x388
2026-12-02 08:10:43 UTC  CROP  P10 P10_c01.jpg scan_box=1361,598,1656,707 size=700x259
2026-12-02 08:10:43 UTC  CROP  P11 P11_c01.jpg scan_box=403,800,523,890 size=700x525
2026-12-02 08:10:43 UTC  CROP  P12 P12_c01.jpg scan_box=1450,861,1667,970 size=700x352
2026-12-02 08:10:43 UTC  CROP  P13 P13_c01.jpg scan_box=257,1056,591,1147 size=700x191
2026-12-02 08:10:43 UTC  CROP  P15 P15_c01.jpg scan_box=1087,1204,1365,1301 size=700x244
2026-12-02 08:10:43 UTC  CROP  P16 P16_c01.jpg scan_box=243,1343,448,1457 size=700x389
2026-12-02 08:10:44 UTC  CROP  P17 P17_c01.jpg scan_box=677,1314,1183,1419 size=700x145
2026-12-02 08:10:44 UTC  CROP  P17 P17_c02.jpg scan_box=685,1410,1209,1508 size=700x131
2026-12-02 08:10:44 UTC  CROP  P18 P18_c01.jpg scan_box=272,1620,849,1753 size=700x161
2026-12-02 08:10:44 UTC  CROP  P19 P19_c01.jpg scan_box=1449,1608,1569,1698 size=700x525
2026-12-02 08:10:44 UTC  CROP  P20 P20_c01.jpg scan_box=462,1748,750,1850 size=700x248
2026-12-02 08:10:44 UTC  CROP  P22 P22_c01.jpg scan_box=594,1867,737,1950 size=700x406
2026-12-02 08:10:45 UTC  CROP  P23 P23_c01.jpg scan_box=1061,1841,1579,1948 size=700x145
2026-12-02 08:10:45 UTC  CROP  P24 P24_c01.jpg scan_box=264,1989,449,2097 size=700x409
2026-12-02 08:10:45 UTC  CROP  P25 P25_c01.jpg scan_box=682,1984,845,2068 size=700x361
2026-12-02 08:10:45 UTC  CROP  P26 P26_c01.jpg scan_box=1194,1960,1588,2068 size=700x192
2026-12-02 08:10:45 UTC  CROP  P28 P28_c01.jpg scan_box=823,2105,1009,2183 size=700x294
2026-12-02 08:10:45 UTC  CROP  P29 P29_c01.jpg scan_box=1177,2082,1484,2192 size=700x251
2026-12-02 08:10:45 UTC  CROP  P30 P30_c01.jpg scan_box=546,2200,674,2268 size=700x372
2026-12-02 08:10:46 UTC  CROP  P31 P31_c01.jpg scan_box=659,2201,829,2283 size=700x338
2026-12-02 08:10:46 UTC  CROP  P31 P31_c02.jpg scan_box=1332,2191,1423,2284 size=685x700
2026-12-02 08:10:46 UTC  CROP  P33 P33_c01.jpg scan_box=1415,2219,1531,2294 size=700x453
2026-12-02 08:10:46 UTC  CROP  P34 P34_c01.jpg scan_box=19,228,321,502 size=700x635
2026-12-02 08:10:46 UTC  CROP  P35 P35_c01.jpg scan_box=13,525,331,995 size=474x700
2026-12-02 08:10:46 UTC  CROP  P35 P35_c02.jpg scan_box=13,969,313,1424 size=462x700
2026-12-02 08:12:51 UTC  READINGS  places=30 letters=60 seen_sha256=290e79f28d3d1836ace682702bdf742012ad096bfe10267907fc9eb9e9e85a82
2026-12-02 08:16:14 UTC  APPLY  places=30 changed=9 page_sha256=bd732d1650fba31878946436f6d2ecd528e5f2a6e1d60e81881070ca5c3fb296 answers_sha256=e3645e5575cab26f72a564fc21dd6e631c51ea8a280086313a00056d0e698145 unknown_commands=0
2026-12-02 08:16:14 UTC  DONE  all conditions hold
2026-12-02 08:23:34 UTC  READINGS  places=30 letters=60 seen_sha256=f6f7b3cf7109abca3046304cfb169ff96e6a75ab7ea338c3a4e96f95ce8fb6df
2026-12-02 08:23:34 UTC  APPLY  places=30 changed=9 page_sha256=bd732d1650fba31878946436f6d2ecd528e5f2a6e1d60e81881070ca5c3fb296 answers_sha256=e3645e5575cab26f72a564fc21dd6e631c51ea8a280086313a00056d0e698145 unknown_commands=0
2026-12-02 08:23:34 UTC  DONE  all conditions hold
2026-12-02 08:30:10 UTC  DONE  all conditions hold
```
