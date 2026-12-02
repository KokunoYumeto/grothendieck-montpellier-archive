# How the run worked: P84_03_84_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_03_84_016

Page: cote 84, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 08:43:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:42 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=31
2026-12-02 08:04:46 UTC  CROP  P02 P02_c01.jpg scan_box=531,281,723,365 size=700x306
2026-12-02 08:04:47 UTC  CROP  P03 P03_c01.jpg scan_box=206,394,567,492 size=700x190
2026-12-02 08:04:47 UTC  CROP  P05 P05_c01.jpg scan_box=597,603,719,704 size=700x580
2026-12-02 08:04:47 UTC  CROP  P06 P06_c01.jpg scan_box=686,550,915,673 size=700x376
2026-12-02 08:04:47 UTC  CROP  P07 P07_c01.jpg scan_box=385,758,986,822 size=700x75
2026-12-02 08:04:47 UTC  CROP  P08 P08_c01.jpg scan_box=365,794,853,867 size=700x105
2026-12-02 08:04:47 UTC  CROP  P09 P09_c01.jpg scan_box=407,855,644,928 size=700x216
2026-12-02 08:04:47 UTC  CROP  P12 P12_c01.jpg scan_box=531,1002,762,1087 size=700x258
2026-12-02 08:04:48 UTC  CROP  P12 P12_c02.jpg scan_box=797,1007,1086,1123 size=700x281
2026-12-02 08:04:48 UTC  CROP  P13 P13_c01.jpg scan_box=183,1140,774,1243 size=700x122
2026-12-02 08:04:48 UTC  CROP  P15 P15_c01.jpg scan_box=1134,1100,1597,1243 size=700x216
2026-12-02 08:04:48 UTC  CROP  P18 P18_c01.jpg scan_box=989,1309,1357,1396 size=700x165
2026-12-02 08:04:48 UTC  CROP  P20 P20_c01.jpg scan_box=1378,1371,1535,1476 size=700x468
2026-12-02 08:04:48 UTC  CROP  P21 P21_c01.jpg scan_box=185,1515,344,1628 size=700x497
2026-12-02 08:04:49 UTC  CROP  P22 P22_c01.jpg scan_box=981,1513,1190,1621 size=700x362
2026-12-02 08:04:49 UTC  CROP  P25 P25_c01.jpg scan_box=1029,1626,1181,1721 size=700x438
2026-12-02 08:04:49 UTC  CROP  P26 P26_c01.jpg scan_box=1462,1591,1661,1695 size=700x366
2026-12-02 08:04:49 UTC  CROP  P27 P27_c01.jpg scan_box=1065,1725,1629,1789 size=700x79
2026-12-02 08:04:49 UTC  CROP  P30 P30_c01.jpg scan_box=863,1919,1368,2007 size=700x122
2026-12-02 08:04:49 UTC  CROP  P31 P31_c01.jpg scan_box=1003,2074,1101,2155 size=700x579
2026-12-02 08:04:50 UTC  CROP  P31 P31_c02.jpg scan_box=590,2209,684,2303 size=700x700
2026-12-02 08:04:50 UTC  CROP  P31 P31_c03.jpg scan_box=915,2205,981,2299 size=491x700
2026-12-02 08:04:50 UTC  CROP  P31 P31_c04.jpg scan_box=1392,2036,1546,2134 size=700x445
2026-12-02 08:06:10 UTC  READINGS  places=24 letters=48 seen_sha256=1e51e00fbc6a0f57b0fa06ccf78afcec7e7c614ceee83afe2584c295091787fd
2026-12-02 08:07:52 UTC  CROP  P13 P13_c02.jpg scan_box=1399,1009,1669,1091 size=700x213
2026-12-02 08:07:52 UTC  CROP  P20 P20_c02.jpg scan_box=1382,1375,1478,1445 size=700x510
2026-12-02 08:07:52 UTC  CROP  P31 P31_c05.jpg scan_box=1622,2036,1683,2154 size=362x700
2026-12-02 08:09:58 UTC  APPLY  places=24 changed=8 page_sha256=a5b41295a89fb7e457d395e46f16e10d71a76e2b30197633e7e84f7993278d16 answers_sha256=5fec39a0bae2f2c9fd59a19812b7bbb90ca0fcc63995464fa5f56cd2375cfaa6 unknown_commands=0
2026-12-02 08:09:58 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:10:20 UTC  CROP  X01 X01_c01.jpg scan_box=366,169,426,252 size=506x700 on=G01
2026-12-02 08:10:21 UTC  CROP  X02 X02_c01.jpg scan_box=1430,1011,1670,1091 size=700x233 on=G02
2026-12-02 08:10:42 UTC  APPLY  places=24 changed=8 page_sha256=a5b41295a89fb7e457d395e46f16e10d71a76e2b30197633e7e84f7993278d16 answers_sha256=5fec39a0bae2f2c9fd59a19812b7bbb90ca0fcc63995464fa5f56cd2375cfaa6 unknown_commands=0
2026-12-02 08:10:42 UTC  DONE  all conditions hold
2026-12-02 08:38:59 UTC  DONE  all conditions hold
2026-12-02 08:41:42 UTC  APPLY  places=24 changed=8 page_sha256=a5b41295a89fb7e457d395e46f16e10d71a76e2b30197633e7e84f7993278d16 answers_sha256=fe61db4bcf90a7d1bc69d282084adbe671bbce62a559f80844d83f0bca7ddffc unknown_commands=0
2026-12-02 08:41:43 UTC  DONE  all conditions hold
2026-12-02 08:41:43 UTC  DONE  all conditions hold
2026-12-02 08:43:26 UTC  DONE  all conditions hold
```
