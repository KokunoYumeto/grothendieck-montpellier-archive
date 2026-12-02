# How the run worked: Q84_10_84_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_10_84_176

Page: cote 84, scan 176. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:27 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=20
2026-12-02 09:15:20 UTC  CROP  P01 P01_c01.jpg scan_box=320,184,528,332 size=700x498 on=page.jpg
2026-12-02 09:15:20 UTC  CROP  P01 P01_c02.jpg scan_box=786,193,963,357 size=700x649
2026-12-02 09:15:21 UTC  CROP  P04 P04_c01.jpg scan_box=619,602,983,684 size=700x158
2026-12-02 09:15:21 UTC  CROP  P05 P05_c01.jpg scan_box=796,667,1303,767 size=700x138
2026-12-02 09:15:21 UTC  CROP  P06 P06_c01.jpg scan_box=140,740,752,835 size=700x109
2026-12-02 09:15:21 UTC  CROP  P07 P07_c01.jpg scan_box=373,829,519,902 size=700x350
2026-12-02 09:15:21 UTC  CROP  P08 P08_c01.jpg scan_box=522,832,681,892 size=700x264
2026-12-02 09:15:22 UTC  CROP  P09 P09_c01.jpg scan_box=742,797,1040,898 size=700x237
2026-12-02 09:15:22 UTC  CROP  P10 P10_c01.jpg scan_box=1138,788,1487,864 size=700x152
2026-12-02 09:15:22 UTC  CROP  P11 P11_c01.jpg scan_box=396,960,762,1122 size=700x310
2026-12-02 09:15:22 UTC  CROP  P12 P12_c01.jpg scan_box=122,1127,470,1220 size=700x187
2026-12-02 09:15:22 UTC  CROP  P13 P13_c01.jpg scan_box=887,1071,1320,1229 size=700x255
2026-12-02 09:15:22 UTC  CROP  P13 P13_c02.jpg scan_box=989,1215,1660,1358 size=700x149
2026-12-02 09:15:23 UTC  CROP  P14 P14_c01.jpg scan_box=356,1377,1229,1527 size=700x120
2026-12-02 09:15:23 UTC  CROP  P15 P15_c01.jpg scan_box=828,1459,1652,1616 size=700x133
2026-12-02 09:15:23 UTC  CROP  P15 P15_c02.jpg scan_box=415,1540,977,1721 size=700x225
2026-12-02 09:15:23 UTC  CROP  P16 P16_c01.jpg scan_box=230,1788,356,1867 size=700x439
2026-12-02 09:15:23 UTC  CROP  P17 P17_c01.jpg scan_box=582,1762,1060,1853 size=700x133
2026-12-02 09:15:24 UTC  CROP  P18 P18_c01.jpg scan_box=894,1886,1007,1970 size=700x520
2026-12-02 09:15:24 UTC  CROP  P19 P19_c01.jpg scan_box=293,1939,406,2020 size=700x502
2026-12-02 09:15:24 UTC  CROP  P20 P20_c01.jpg scan_box=832,1985,1151,2081 size=700x211
2026-12-02 09:15:24 UTC  CROP  P21 P21_c01.jpg scan_box=1192,1608,1508,1812 size=700x452 on=G04
2026-12-02 09:15:24 UTC  CROP  P22 P22_c01.jpg scan_box=1147,1848,1598,2142 size=700x456 on=G04
2026-12-02 09:16:12 UTC  CROP  P01 P01_c03.jpg scan_box=152,24,1152,152 size=700x90 on=page.jpg
2026-12-02 09:16:13 UTC  CROP  P13 P13_c03.jpg scan_box=1033,1163,1263,1235 size=700x219
2026-12-02 09:17:00 UTC  READINGS  places=20 letters=35 seen_sha256=3f1829b5cf633d31446ac582d67d74ca768d205008d3c151a3f808aba90e2685
2026-12-02 09:18:50 UTC  CROP  X01 X01_c01.jpg scan_box=40,408,530,481 size=700x104 on=G01
2026-12-02 09:26:52 UTC  APPLY  places=20 changed=14 page_sha256=f9b1a534ffb36e630d8aa8e06031458f7d4ef281e4dde69c2230ef0247664baa answers_sha256=221d3c54651188fc3ed2085abe76dd2e085472c02b6cec0b72bca3d66da577b7 unknown_commands=0
2026-12-02 09:26:52 UTC  DONE  all conditions hold
2026-12-02 09:52:00 UTC  DONE  all conditions hold
```
