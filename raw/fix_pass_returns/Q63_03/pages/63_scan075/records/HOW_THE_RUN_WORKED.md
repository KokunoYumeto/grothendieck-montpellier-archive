# How the run worked: Q63_03_63_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_03_63_075

Page: cote 63, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:49 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=27
2026-12-02 08:21:21 UTC  CROP  P01 P01_c01.jpg scan_box=216,97,408,176 size=700x288
2026-12-02 08:21:21 UTC  CROP  P02 P02_c01.jpg scan_box=257,227,618,291 size=700x124
2026-12-02 08:21:21 UTC  CROP  P03 P03_c01.jpg scan_box=1431,291,1665,444 size=700x458
2026-12-02 08:21:21 UTC  CROP  P03 P03_c02.jpg scan_box=851,324,1067,476 size=700x493
2026-12-02 08:21:21 UTC  CROP  P04 P04_c01.jpg scan_box=607,477,933,555 size=700x167
2026-12-02 08:21:22 UTC  CROP  P05 P05_c01.jpg scan_box=548,612,839,709 size=700x233
2026-12-02 08:21:22 UTC  CROP  P05 P05_c02.jpg scan_box=1180,601,1341,685 size=700x365
2026-12-02 08:21:22 UTC  CROP  P06 P06_c01.jpg scan_box=245,776,443,853 size=700x272
2026-12-02 08:21:22 UTC  CROP  P07 P07_c01.jpg scan_box=746,781,1033,841 size=700x146
2026-12-02 08:21:22 UTC  CROP  P08 P08_c01.jpg scan_box=1331,770,1496,836 size=700x280
2026-12-02 08:21:22 UTC  CROP  P10 P10_c01.jpg scan_box=969,907,1417,986 size=700x123
2026-12-02 08:21:23 UTC  CROP  P12 P12_c01.jpg scan_box=268,1223,443,1306 size=700x332
2026-12-02 08:21:35 UTC  CROP  P13 P13_c01.jpg scan_box=1469,1423,1633,1484 size=700x260
2026-12-02 08:21:35 UTC  CROP  P14 P14_c01.jpg scan_box=1463,1375,1664,1477 size=700x355
2026-12-02 08:21:35 UTC  CROP  P15 P15_c01.jpg scan_box=264,1623,458,1715 size=700x332
2026-12-02 08:21:35 UTC  CROP  P17 P17_c01.jpg scan_box=764,1635,838,1698 size=700x596
2026-12-02 08:21:35 UTC  CROP  P18 P18_c01.jpg scan_box=578,1761,704,1832 size=700x394
2026-12-02 08:21:36 UTC  CROP  P19 P19_c01.jpg scan_box=1226,1723,1374,1787 size=700x303
2026-12-02 08:21:36 UTC  CROP  P20 P20_c01.jpg scan_box=1401,1720,1583,1787 size=700x258
2026-12-02 08:21:36 UTC  CROP  P22 P22_c01.jpg scan_box=864,1961,990,2032 size=700x394
2026-12-02 08:21:36 UTC  CROP  P23 P23_c01.jpg scan_box=1189,1975,1246,2023 size=700x589
2026-12-02 08:21:36 UTC  CROP  P24 P24_c01.jpg scan_box=1469,2003,1612,2053 size=700x245
2026-12-02 08:21:36 UTC  CROP  P25 P25_c01.jpg scan_box=1275,2043,1370,2086 size=700x317
2026-12-02 08:21:36 UTC  CROP  P26 P26_c01.jpg scan_box=1547,2035,1610,2102 size=658x700
2026-12-02 08:22:38 UTC  READINGS  places=22 letters=44 seen_sha256=72abe2c78d5ec6261bd13c4099451a4d33d15012be4ce2d9c9a426df21f94246
2026-12-02 08:23:43 UTC  CROP  P10 P10_c02.jpg scan_box=362,921,684,996 size=700x163
2026-12-02 08:23:43 UTC  CROP  P12 P12_c02.jpg scan_box=977,1123,1176,1206 size=700x292
2026-12-02 08:23:43 UTC  CROP  P22 P22_c02.jpg scan_box=259,1947,515,2032 size=700x232
2026-12-02 08:23:43 UTC  CROP  P04 P04_c02.jpg scan_box=795,485,1211,588 size=700x173
2026-12-02 08:26:29 UTC  APPLY  places=22 changed=14 page_sha256=a3701c9ab5dc0206ceb68240874243367aa5c10369cd57837b6d5a0537521b02 answers_sha256=88d73f0b2751a845ba57fce6136dde9af93bb3e2a49d4681160ebd7b2fe12191 unknown_commands=0
2026-12-02 08:26:30 UTC  DONE  all conditions hold
2026-12-02 09:03:58 UTC  DONE  all conditions hold
```
