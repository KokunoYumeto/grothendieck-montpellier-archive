# How the run worked: Q62_10_62_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_10_62_007

Page: cote 62, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| PLAIN | 1 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: P30 (none (G04 x1.00)).

## The log

```
2026-12-02 11:25:15 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=36
2026-12-02 11:26:44 UTC  CROP  P01 P01_c01.jpg scan_box=293,18,450,90 size=700x321
2026-12-02 11:26:44 UTC  CROP  P03 P03_c01.jpg scan_box=1456,94,1646,178 size=700x309
2026-12-02 11:26:44 UTC  CROP  P08 P08_c01.jpg scan_box=1197,397,1289,461 size=700x487
2026-12-02 11:26:45 UTC  CROP  P10 P10_c01.jpg scan_box=648,641,1026,751 size=700x204
2026-12-02 11:26:45 UTC  CROP  P11 P11_c01.jpg scan_box=1118,650,1205,728 size=700x628
2026-12-02 11:26:45 UTC  CROP  P12 P12_c01.jpg scan_box=1399,645,1494,731 size=700x634
2026-12-02 11:26:45 UTC  CROP  P13 P13_c01.jpg scan_box=330,734,555,834 size=700x311
2026-12-02 11:26:45 UTC  CROP  P14 P14_c01.jpg scan_box=656,727,750,807 size=700x596
2026-12-02 11:26:46 UTC  CROP  P15 P15_c01.jpg scan_box=989,727,1136,806 size=700x376
2026-12-02 11:26:46 UTC  CROP  P16 P16_c01.jpg scan_box=518,832,671,928 size=700x439
2026-12-02 11:26:46 UTC  CROP  P17 P17_c01.jpg scan_box=840,817,1105,919 size=700x269
2026-12-02 11:26:46 UTC  CROP  P18 P18_c01.jpg scan_box=1167,824,1356,899 size=700x278
2026-12-02 11:26:46 UTC  CROP  P19 P19_c01.jpg scan_box=1384,817,1588,889 size=700x247
2026-12-02 11:26:46 UTC  CROP  P20 P20_c01.jpg scan_box=614,977,692,1070 size=587x700
2026-12-02 11:26:47 UTC  CROP  P22 P22_c01.jpg scan_box=1160,1113,1249,1228 size=542x700
2026-12-02 11:26:47 UTC  CROP  P23 P23_c01.jpg scan_box=808,1350,887,1457 size=517x700
2026-12-02 11:26:47 UTC  CROP  P25 P25_c01.jpg scan_box=602,1584,1069,1692 size=700x162
2026-12-02 11:26:47 UTC  CROP  P25 P25_c02.jpg scan_box=1022,1573,1311,1641 size=700x165
2026-12-02 11:26:47 UTC  CROP  P26 P26_c01.jpg scan_box=1209,1620,1389,1687 size=700x261
2026-12-02 11:26:47 UTC  CROP  P27 P27_c01.jpg scan_box=1106,1700,1205,1758 size=700x410
2026-12-02 11:26:48 UTC  CROP  P28 P28_c01.jpg scan_box=1362,1672,1513,1746 size=700x343
2026-12-02 11:26:48 UTC  CROP  P29 P29_c01.jpg scan_box=1315,1858,1558,1937 size=700x228
2026-12-02 11:26:48 UTC  CROP  P32 P32_c01.jpg scan_box=728,2012,844,2076 size=700x386
2026-12-02 11:26:48 UTC  CROP  P33 P33_c01.jpg scan_box=1066,2001,1179,2063 size=700x384
2026-12-02 11:26:48 UTC  CROP  P34 P34_c01.jpg scan_box=1165,2000,1398,2061 size=700x183
2026-12-02 11:26:48 UTC  CROP  P35 P35_c01.jpg scan_box=412,2071,539,2135 size=700x353
2026-12-02 11:26:49 UTC  CROP  P36 P36_c01.jpg scan_box=608,2062,736,2133 size=700x388
2026-12-02 11:29:09 UTC  READINGS  places=29 letters=56 seen_sha256=13e903296f772cf15f9a7c3c77bc159725ecf2519cb49b5eff2c52ebe42478d2
2026-12-02 11:31:31 UTC  CROP  P26 P26_c02.jpg scan_box=1389,1620,1576,1682 size=700x232
2026-12-02 11:31:31 UTC  CROP  P18 P18_c02.jpg scan_box=820,812,1371,919 size=700x136
2026-12-02 11:31:32 UTC  CROP  X01 X01_c01.jpg scan_box=1182,560,1457,659 size=700x252 on=G02
2026-12-02 11:31:32 UTC  CROP  P07 P07_c01.jpg scan_box=1096,288,1241,370 size=700x396 on=G01
2026-12-02 11:31:32 UTC  CROP  P28 P28_c02.jpg scan_box=1355,1675,1537,1736 size=700x235
2026-12-02 11:34:33 UTC  APPLY  places=29 changed=13 page_sha256=e1858cdff9394f9b8bcd00565778bc840426404160d80439fece542c5d7382bb answers_sha256=d5c986eacc8a4318235c9c3d7d3cb27e8b25ba772546173aabb8ebcf4644060a unknown_commands=0
2026-12-02 11:34:33 UTC  DONE  all conditions hold
2026-12-02 12:09:59 UTC  DONE  all conditions hold
```
