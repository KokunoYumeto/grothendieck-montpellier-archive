# How the run worked: FIXA65_83_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_083

Page: cote 83, scan 83. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:18:46 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-01 15:19:06 UTC  CROP  P01 P01_c01.jpg scan_box=400,49,710,136 size=700x196
2026-12-01 15:19:06 UTC  CROP  P01 P01_c02.jpg scan_box=772,362,957,451 size=700x337
2026-12-01 15:19:06 UTC  CROP  P02 P02_c01.jpg scan_box=446,441,913,524 size=700x124
2026-12-01 15:19:06 UTC  CROP  P02 P02_c02.jpg scan_box=451,503,857,615 size=700x193
2026-12-01 15:19:06 UTC  CROP  P02 P02_c03.jpg scan_box=783,444,1206,568 size=700x205
2026-12-01 15:19:06 UTC  CROP  P03 P03_c01.jpg scan_box=471,621,652,700 size=700x306
2026-12-01 15:19:06 UTC  CROP  P03 P03_c02.jpg scan_box=854,647,1071,721 size=700x239
2026-12-01 15:19:06 UTC  CROP  P03 P03_c03.jpg scan_box=1284,656,1492,719 size=700x212
2026-12-01 15:19:06 UTC  CROP  P04 P04_c01.jpg scan_box=488,715,574,786 size=700x578
2026-12-01 15:19:06 UTC  CROP  P04 P04_c02.jpg scan_box=487,793,581,850 size=700x424
2026-12-01 15:19:06 UTC  CROP  P04 P04_c03.jpg scan_box=827,888,1177,960 size=700x144
2026-12-01 15:19:06 UTC  CROP  P05 P05_c01.jpg scan_box=1279,993,1613,1057 size=700x134
2026-12-01 15:19:06 UTC  CROP  P07 P07_c01.jpg scan_box=352,1085,436,1156 size=700x592
2026-12-01 15:19:06 UTC  CROP  P08 P08_c01.jpg scan_box=563,1078,1006,1164 size=700x136
2026-12-01 15:19:07 UTC  CROP  P09 P09_c01.jpg scan_box=1105,1080,1493,1172 size=700x166
2026-12-01 15:19:07 UTC  CROP  P10 P10_c01.jpg scan_box=1495,1109,1648,1175 size=700x302
2026-12-01 15:19:07 UTC  CROP  P13 P13_c01.jpg scan_box=377,1564,629,1634 size=700x194
2026-12-01 15:19:07 UTC  CROP  P13 P13_c02.jpg scan_box=677,1554,853,1631 size=700x306
2026-12-01 15:19:07 UTC  CROP  P13 P13_c03.jpg scan_box=885,1550,1335,1625 size=700x117
2026-12-01 15:19:07 UTC  CROP  P14 P14_c01.jpg scan_box=447,1652,590,1712 size=700x294
2026-12-01 15:19:07 UTC  CROP  P15 P15_c01.jpg scan_box=1172,1735,1288,1794 size=700x356
2026-12-01 15:19:07 UTC  CROP  P16 P16_c01.jpg scan_box=1156,1808,1283,1867 size=700x325
2026-12-01 15:19:07 UTC  CROP  P17 P17_c01.jpg scan_box=955,1881,1077,1946 size=700x373
2026-12-01 15:19:07 UTC  CROP  P19 P19_c01.jpg scan_box=586,1970,1096,2020 size=700x69
2026-12-01 15:19:07 UTC  CROP  P20 P20_c01.jpg scan_box=222,2011,331,2074 size=700x405
2026-12-01 15:19:07 UTC  CROP  P21 P21_c01.jpg scan_box=670,2109,854,2169 size=700x228
2026-12-01 15:19:07 UTC  CROP  P22 P22_c01.jpg scan_box=509,2179,612,2241 size=700x421
2026-12-01 15:19:07 UTC  CROP  P23 P23_c01.jpg scan_box=891,2289,978,2346 size=700x459
2026-12-01 15:19:39 UTC  READINGS  places=19 letters=33 seen_sha256=5d6c27eae88cfb11ef293b565b4c10fbe0409a87a8ce362a16fd3aef65deba28
2026-12-01 15:20:02 UTC  CROP  P02 P02_c04.jpg scan_box=541,448,732,510 size=700x227 on=G02
2026-12-01 15:20:02 UTC  CROP  P03 P03_c04.jpg scan_box=361,722,448,784 size=700x499 on=G02
2026-12-01 15:20:02 UTC  CROP  P04 P04_c04.jpg scan_box=690,793,935,854 size=700x174 on=G03
2026-12-01 15:20:02 UTC  CROP  P08 P08_c02.jpg scan_box=962,1066,1421,1169 size=700x157 on=G03
2026-12-01 15:20:02 UTC  CROP  P13 P13_c04.jpg scan_box=363,1541,643,1638 size=700x242 on=G04
2026-12-01 15:20:02 UTC  CROP  P14 P14_c02.jpg scan_box=944,1650,1265,1737 size=700x190 on=G04
2026-12-01 15:20:02 UTC  CROP  P20 P20_c02.jpg scan_box=758,2023,1028,2092 size=700x179 on=G05
2026-12-01 15:20:02 UTC  CROP  P19 P19_c02.jpg scan_box=616,1963,811,2019 size=700x201 on=G05
2026-12-01 15:21:03 UTC  APPLY  places=19 changed=6 page_sha256=e74a3fd32d8c4fd0da697e0f4b5f034d7f9b44609c8f731fe9c2ba2ae15d50cc answers_sha256=dafaab5970fae3bb5f7ddac08a025dcf9690a3c513083e00e9f13f147c994bb1 unknown_commands=0
2026-12-01 15:21:03 UTC  DONE  all conditions hold
2026-12-01 15:38:53 UTC  DONE  all conditions hold
```
