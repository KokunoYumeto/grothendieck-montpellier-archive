# How the run worked: Q137_01_137_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_01_137_002

Page: cote 137, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 13 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 13 |
| low | 9 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:18:46 UTC  PLACES  places=30 pictures=1 his=0 placed_by_map=36
2026-12-02 08:21:05 UTC  CROP  P01 P01_c01.jpg scan_box=159,66,377,148 size=700x263
2026-12-02 08:21:05 UTC  CROP  P03 P03_c01.jpg scan_box=1080,47,1628,152 size=700x134 on=page.jpg
2026-12-02 08:21:05 UTC  CROP  P05 P05_c01.jpg scan_box=747,144,1099,213 size=700x137
2026-12-02 08:21:05 UTC  CROP  P06 P06_c01.jpg scan_box=882,217,1406,301 size=700x112
2026-12-02 08:21:05 UTC  CROP  P08 P08_c01.jpg scan_box=220,364,1070,442 size=700x64
2026-12-02 08:21:05 UTC  CROP  P09 P09_c01.jpg scan_box=159,492,435,584 size=700x233
2026-12-02 08:21:05 UTC  CROP  P10 P10_c01.jpg scan_box=696,494,1620,583 size=700x67 on=page.jpg
2026-12-02 08:21:06 UTC  CROP  P11 P11_c01.jpg scan_box=321,599,517,683 size=700x300
2026-12-02 08:21:06 UTC  CROP  P12 P12_c01.jpg scan_box=507,579,807,662 size=700x194
2026-12-02 08:21:06 UTC  CROP  P13 P13_c01.jpg scan_box=195,662,818,754 size=700x103
2026-12-02 08:21:06 UTC  CROP  P14 P14_c01.jpg scan_box=216,751,1009,832 size=700x72
2026-12-02 08:21:06 UTC  CROP  P15 P15_c01.jpg scan_box=237,841,801,926 size=700x105
2026-12-02 08:21:06 UTC  CROP  P16 P16_c01.jpg scan_box=787,851,1406,1013 size=700x183
2026-12-02 08:21:07 UTC  CROP  P17 P17_c01.jpg scan_box=197,1013,784,1166 size=700x182
2026-12-02 08:21:26 UTC  CROP  P18 P18_c01.jpg scan_box=602,1227,1350,1323 size=700x90
2026-12-02 08:21:26 UTC  CROP  P20 P20_c01.jpg scan_box=369,1318,631,1424 size=700x283
2026-12-02 08:21:26 UTC  CROP  P22 P22_c01.jpg scan_box=1232,1313,1648,1401 size=700x148 on=page.jpg
2026-12-02 08:21:26 UTC  CROP  P24 P24_c01.jpg scan_box=673,1423,851,1506 size=700x326
2026-12-02 08:21:26 UTC  CROP  P26 P26_c01.jpg scan_box=218,1509,873,1689 size=700x192
2026-12-02 08:21:27 UTC  CROP  P27 P27_c01.jpg scan_box=1264,1628,1640,1812 size=700x343 on=page.jpg
2026-12-02 08:21:27 UTC  CROP  P28 P28_c01.jpg scan_box=232,1874,385,1978 size=700x476
2026-12-02 08:21:27 UTC  CROP  P29 P29_c01.jpg scan_box=1228,1856,1636,1956 size=700x172 on=page.jpg
2026-12-02 08:21:27 UTC  CROP  P30 P30_c01.jpg scan_box=310,1985,520,2071 size=700x287
2026-12-02 08:21:27 UTC  CROP  P31 P31_c01.jpg scan_box=1064,1963,1640,2108 size=700x176 on=page.jpg
2026-12-02 08:21:27 UTC  CROP  P33 P33_c01.jpg scan_box=520,2159,967,2291 size=700x207
2026-12-02 08:21:28 UTC  CROP  P34 P34_c01.jpg scan_box=1022,2092,1417,2203 size=700x197
2026-12-02 08:21:28 UTC  CROP  P35 P35_c01.jpg scan_box=1104,2167,1648,2291 size=700x160 on=page.jpg
2026-12-02 08:21:28 UTC  CROP  P36 P36_c01.jpg scan_box=400,2247,1032,2327 size=700x89 on=page.jpg
2026-12-02 08:21:28 UTC  CROP  P37 P37_c01.jpg scan_box=32,131,188,407 size=396x700
2026-12-02 08:21:28 UTC  CROP  P38 P38_c01.jpg scan_box=0,2099,228,2355 size=623x700
2026-12-02 08:22:38 UTC  CROP  P09 P09_c02.jpg scan_box=52,518,328,599 size=700x205 on=page.jpg
2026-12-02 08:22:38 UTC  CROP  P14 P14_c02.jpg scan_box=757,732,1305,811 size=700x101
2026-12-02 08:22:39 UTC  CROP  P17 P17_c02.jpg scan_box=852,1077,1608,1213 size=700x126 on=page.jpg
2026-12-02 08:23:17 UTC  READINGS  places=30 letters=56 seen_sha256=c30b0cc12a51af968abeec151f199defa2e577cdeaca626342135d1130e6f26e
2026-12-02 08:24:03 UTC  CROP  P01 P01_c02.jpg scan_box=152,11,808,72 size=700x65 on=page.jpg
2026-12-02 08:24:03 UTC  CROP  P38 P38_c02.jpg scan_box=36,387,220,583 size=657x700
2026-12-02 08:24:03 UTC  CROP  X01 X01_c01.jpg scan_box=1111,1315,1276,1395 size=700x339 on=G01
2026-12-02 08:26:40 UTC  APPLY  places=30 changed=25 page_sha256=f84c7ed24a0079e125787e3e17efe1323a8f4b13de7ecedda0e2e17bacab7eb8 answers_sha256=5fc484e98019f25854c40052184441b9bda882f17e75aecb35d2db540f4c3213 unknown_commands=0
2026-12-02 08:26:40 UTC  DONE  all conditions hold
2026-12-02 09:05:44 UTC  DONE  all conditions hold
```
