# How the run worked: Q85_01_85_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_01_85_006

Page: cote 85, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:10 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=41
2026-12-02 08:37:49 UTC  CROP  P01 P01_c01.jpg scan_box=780,180,965,267 size=700x329
2026-12-02 08:37:49 UTC  CROP  P02 P02_c01.jpg scan_box=478,280,655,345 size=700x257
2026-12-02 08:37:49 UTC  CROP  P02 P02_c02.jpg scan_box=990,269,1349,352 size=700x162
2026-12-02 08:37:50 UTC  CROP  P03 P03_c01.jpg scan_box=1393,271,1564,339 size=700x278
2026-12-02 08:37:50 UTC  CROP  P04 P04_c01.jpg scan_box=805,358,1180,415 size=700x106
2026-12-02 08:37:50 UTC  CROP  P08 P08_c01.jpg scan_box=856,614,1056,685 size=700x248
2026-12-02 08:37:50 UTC  CROP  P10 P10_c01.jpg scan_box=479,682,834,768 size=700x170
2026-12-02 08:37:50 UTC  CROP  P10 P10_c02.jpg scan_box=844,683,1196,763 size=700x159
2026-12-02 08:37:51 UTC  CROP  P10 P10_c03.jpg scan_box=1228,680,1621,765 size=700x151
2026-12-02 08:37:51 UTC  CROP  P12 P12_c01.jpg scan_box=604,733,1031,818 size=700x139
2026-12-02 08:37:51 UTC  CROP  P13 P13_c01.jpg scan_box=1047,754,1166,824 size=700x412
2026-12-02 08:37:51 UTC  CROP  P14 P14_c01.jpg scan_box=1575,749,1645,802 size=700x530
2026-12-02 08:37:51 UTC  CROP  P18 P18_c01.jpg scan_box=422,889,1029,1013 size=700x143
2026-12-02 08:37:52 UTC  CROP  P18 P18_c02.jpg scan_box=1220,887,1639,995 size=700x180
2026-12-02 08:37:52 UTC  CROP  P20 P20_c01.jpg scan_box=463,1167,784,1244 size=700x168
2026-12-02 08:37:52 UTC  CROP  P21 P21_c01.jpg scan_box=432,1239,768,1313 size=700x154
2026-12-02 08:37:52 UTC  CROP  P22 P22_c01.jpg scan_box=207,1341,360,1413 size=700x329
2026-12-02 08:37:52 UTC  CROP  P23 P23_c01.jpg scan_box=1360,1341,1578,1413 size=700x231
2026-12-02 08:37:52 UTC  CROP  P24 P24_c01.jpg scan_box=433,1400,606,1508 size=700x437
2026-12-02 08:37:53 UTC  CROP  P25 P25_c01.jpg scan_box=1157,1418,1279,1492 size=700x425
2026-12-02 08:37:53 UTC  CROP  P26 P26_c01.jpg scan_box=797,1506,941,1573 size=700x326
2026-12-02 08:37:53 UTC  CROP  P27 P27_c01.jpg scan_box=1168,1495,1251,1569 size=700x624
2026-12-02 08:37:53 UTC  CROP  P29 P29_c01.jpg scan_box=323,1595,416,1663 size=700x512
2026-12-02 08:37:53 UTC  CROP  P31 P31_c01.jpg scan_box=619,1661,999,1748 size=700x160
2026-12-02 08:37:53 UTC  CROP  P33 P33_c01.jpg scan_box=144,1653,195,1714 size=585x700
2026-12-02 08:37:54 UTC  CROP  P34 P34_c01.jpg scan_box=195,1674,254,1756 size=504x700
2026-12-02 08:37:54 UTC  CROP  P35 P35_c01.jpg scan_box=696,1811,984,1882 size=700x173
2026-12-02 08:37:54 UTC  CROP  P36 P36_c01.jpg scan_box=725,2005,810,2074 size=700x568
2026-12-02 08:37:54 UTC  CROP  P37 P37_c01.jpg scan_box=890,1985,1262,2068 size=700x156
2026-12-02 08:37:54 UTC  CROP  P38 P38_c01.jpg scan_box=233,2102,741,2183 size=700x112
2026-12-02 08:37:54 UTC  CROP  P39 P39_c01.jpg scan_box=901,2076,1168,2169 size=700x244
2026-12-02 08:37:55 UTC  CROP  P40 P40_c01.jpg scan_box=1300,2068,1474,2148 size=700x322
2026-12-02 08:37:55 UTC  CROP  P42 P42_c01.jpg scan_box=760,2170,958,2263 size=700x329
2026-12-02 08:37:55 UTC  CROP  P43 P43_c01.jpg scan_box=483,2243,892,2328 size=700x145
2026-12-02 08:39:07 UTC  CROP  P08 P08_c02.jpg scan_box=950,634,1049,680 size=700x325
2026-12-02 08:39:07 UTC  CROP  P24 P24_c02.jpg scan_box=488,1510,736,1575 size=700x183
2026-12-02 08:39:59 UTC  READINGS  places=31 letters=60 seen_sha256=5d9979cb9bd1d965618576d25f77408583f9dab6b62c93a01231e45387056ba3
2026-12-02 08:41:53 UTC  CROP  X01 X01_c01.jpg scan_box=233,2179,677,2252 size=700x115 on=G06
2026-12-02 08:44:24 UTC  APPLY  places=31 changed=15 page_sha256=0aff8a06f2e4ad400df860a293d521e50c1e605087d3b8d9a8ed1c02da63516c answers_sha256=4a1b1204cf1f7464a2596a71c8360397be6c40db893e8b0975b594cb77dbf37f unknown_commands=0
2026-12-02 08:44:24 UTC  DONE  all conditions hold
2026-12-02 08:55:47 UTC  DONE  all conditions hold
2026-12-02 09:01:23 UTC  DONE  all conditions hold
```
