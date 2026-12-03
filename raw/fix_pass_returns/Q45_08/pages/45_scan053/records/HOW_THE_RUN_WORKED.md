# How the run worked: Q45_08_45_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_08_45_053

Page: cote 45, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 20:51:50 UTC.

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
| a letter | 11 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 7 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 2 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: P16 (none (G02 x1.00)), P32 (none (G06 x1.00)).

## The log

```
2026-12-03 20:41:28 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=40
2026-12-03 20:41:38 UTC  CROP  P03 P03_c01.jpg scan_box=384,207,749,284 size=700x148
2026-12-03 20:41:38 UTC  CROP  P04 P04_c01.jpg scan_box=1049,228,1249,312 size=700x294
2026-12-03 20:41:38 UTC  CROP  P05 P05_c01.jpg scan_box=388,287,815,378 size=700x149
2026-12-03 20:41:38 UTC  CROP  P08 P08_c01.jpg scan_box=1501,400,1660,458 size=700x255
2026-12-03 20:41:38 UTC  CROP  P09 P09_c01.jpg scan_box=388,388,816,482 size=700x154
2026-12-03 20:41:38 UTC  CROP  P11 P11_c01.jpg scan_box=1313,454,1426,530 size=700x471
2026-12-03 20:41:38 UTC  CROP  P12 P12_c01.jpg scan_box=233,602,354,705 size=700x596
2026-12-03 20:41:38 UTC  CROP  P13 P13_c01.jpg scan_box=707,619,1266,694 size=700x94
2026-12-03 20:41:38 UTC  CROP  P13 P13_c02.jpg scan_box=1271,626,1620,711 size=700x170
2026-12-03 20:41:38 UTC  CROP  P14 P14_c01.jpg scan_box=1204,698,1507,747 size=700x113
2026-12-03 20:41:39 UTC  CROP  P15 P15_c01.jpg scan_box=613,737,841,786 size=700x150
2026-12-03 20:41:39 UTC  CROP  P17 P17_c01.jpg scan_box=1039,736,1485,797 size=700x96
2026-12-03 20:41:39 UTC  CROP  P18 P18_c01.jpg scan_box=1496,737,1672,805 size=700x270
2026-12-03 20:41:52 UTC  CROP  P20 P20_c01.jpg scan_box=55,945,237,1037 size=700x354
2026-12-03 20:41:52 UTC  CROP  P21 P21_c01.jpg scan_box=47,1020,566,1102 size=700x111
2026-12-03 20:41:52 UTC  CROP  P21 P21_c02.jpg scan_box=519,1022,857,1111 size=700x184
2026-12-03 20:41:52 UTC  CROP  P21 P21_c03.jpg scan_box=127,1100,625,1412 size=700x439 on=G04
2026-12-03 20:41:52 UTC  CROP  P22 P22_c01.jpg scan_box=622,1321,1162,1406 size=700x110 on=G04
2026-12-03 20:41:52 UTC  CROP  P22 P22_c02.jpg scan_box=1142,1313,1562,1430 size=700x195 on=G04
2026-12-03 20:41:52 UTC  CROP  P25 P25_c01.jpg scan_box=1417,1431,1655,1521 size=700x265 on=G05
2026-12-03 20:41:52 UTC  CROP  P26 P26_c01.jpg scan_box=753,1513,838,1595 size=700x675 on=G05
2026-12-03 20:41:53 UTC  CROP  P27 P27_c01.jpg scan_box=339,1602,517,1687 size=700x334
2026-12-03 20:41:53 UTC  CROP  P28 P28_c01.jpg scan_box=694,1578,1249,1667 size=700x112
2026-12-03 20:41:53 UTC  CROP  P29 P29_c01.jpg scan_box=840,1667,1008,1742 size=700x312
2026-12-03 20:41:53 UTC  CROP  P33 P33_c01.jpg scan_box=1256,1710,1580,1817 size=700x231
2026-12-03 20:41:53 UTC  CROP  P34 P34_c01.jpg scan_box=363,1848,690,1924 size=700x163
2026-12-03 20:41:53 UTC  CROP  P35 P35_c01.jpg scan_box=699,1795,1014,1895 size=700x222
2026-12-03 20:41:53 UTC  CROP  P39 P39_c01.jpg scan_box=396,2031,1140,2104 size=700x69
2026-12-03 20:41:53 UTC  CROP  P40 P40_c01.jpg scan_box=1276,2031,1554,2096 size=700x164
2026-12-03 20:41:53 UTC  CROP  P41 P41_c01.jpg scan_box=1082,894,1680,1064 size=700x199 on=G03
2026-12-03 20:41:53 UTC  CROP  P42 P42_c01.jpg scan_box=385,2078,1034,2149 size=700x77 on=G06
2026-12-03 20:41:53 UTC  CROP  P42 P42_c02.jpg scan_box=1007,2078,1654,2145 size=700x72 on=G06
2026-12-03 20:41:53 UTC  CROP  P38 P38_c01.jpg scan_box=1082,1887,1595,1985 size=700x134 on=G06
2026-12-03 20:43:55 UTC  READINGS  places=30 letters=58 seen_sha256=aeb27de5934b13a7a254120e629d7a82fc01f7840ef466b3f5aab9e055345d88
2026-12-03 20:45:03 UTC  APPLY  places=30 changed=13 page_sha256=67480568a62590eefa11710ae9b70b956dc212c8e20893716a27ca41b14342cf answers_sha256=56039260a61b69ab88107bb1ccc4125b622508677d5f4f1343611c78143880c1 unknown_commands=0
2026-12-03 20:45:03 UTC  DONE  all conditions hold
2026-12-03 20:45:08 UTC  APPLY  places=30 changed=14 page_sha256=332a8f98aa247fdd23dd7ce373c1ca8bd8cdde510665a0d5b014a0cd14062ee9 answers_sha256=56039260a61b69ab88107bb1ccc4125b622508677d5f4f1343611c78143880c1 unknown_commands=0
2026-12-03 20:45:08 UTC  DONE  all conditions hold
2026-12-03 20:51:50 UTC  DONE  all conditions hold
```
