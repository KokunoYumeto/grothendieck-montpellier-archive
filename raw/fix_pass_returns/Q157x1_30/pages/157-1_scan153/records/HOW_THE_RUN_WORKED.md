# How the run worked: Q157x1_30_157-1_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_30_157-1_153

Page: cote 157-1, scan 153. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 13 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:32 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=36
2026-12-03 15:07:03 UTC  CROP  P01 P01_c01.jpg scan_box=209,17,303,85 size=700x506
2026-12-03 15:07:03 UTC  CROP  P02 P02_c01.jpg scan_box=1294,16,1623,67 size=700x109
2026-12-03 15:07:04 UTC  CROP  P03 P03_c01.jpg scan_box=225,175,472,228 size=700x150
2026-12-03 15:07:04 UTC  CROP  P05 P05_c01.jpg scan_box=1335,162,1432,226 size=700x462
2026-12-03 15:07:04 UTC  CROP  P06 P06_c01.jpg scan_box=1463,157,1659,222 size=700x232
2026-12-03 15:07:04 UTC  CROP  P08 P08_c01.jpg scan_box=1260,335,1366,409 size=700x489
2026-12-03 15:07:04 UTC  CROP  P10 P10_c01.jpg scan_box=1520,474,1664,543 size=700x335
2026-12-03 15:07:05 UTC  CROP  P13 P13_c01.jpg scan_box=1303,619,1659,715 size=700x189
2026-12-03 15:07:05 UTC  CROP  P16 P16_c01.jpg scan_box=911,750,1550,848 size=700x107
2026-12-03 15:07:05 UTC  CROP  P21 P21_c01.jpg scan_box=479,1200,711,1322 size=700x368 on=G05
2026-12-03 15:07:05 UTC  CROP  P22 P22_c01.jpg scan_box=1080,1149,1232,1242 size=700x428 on=G05
2026-12-03 15:07:05 UTC  CROP  P23 P23_c01.jpg scan_box=875,1257,1004,1367 size=700x597 on=G05
2026-12-03 15:07:06 UTC  CROP  P24 P24_c01.jpg scan_box=1069,1302,1328,1407 size=700x284 on=G05
2026-12-03 15:07:06 UTC  CROP  P25 P25_c01.jpg scan_box=280,1511,520,1611 size=700x292 on=G05
2026-12-03 15:07:06 UTC  CROP  P26 P26_c01.jpg scan_box=562,1453,883,1569 size=700x253 on=G05
2026-12-03 15:07:06 UTC  CROP  P27 P27_c01.jpg scan_box=873,1505,1055,1607 size=700x392
2026-12-03 15:07:06 UTC  CROP  P28 P28_c01.jpg scan_box=1350,1434,1623,1548 size=700x292
2026-12-03 15:07:07 UTC  CROP  P30 P30_c01.jpg scan_box=295,1669,478,1738 size=700x264
2026-12-03 15:07:07 UTC  CROP  P31 P31_c01.jpg scan_box=1026,1614,1177,1709 size=700x440
2026-12-03 15:07:07 UTC  CROP  P32 P32_c01.jpg scan_box=946,1825,1645,1951 size=700x126
2026-12-03 15:07:07 UTC  CROP  P33 P33_c01.jpg scan_box=733,1942,958,2034 size=700x286
2026-12-03 15:07:07 UTC  CROP  P35 P35_c01.jpg scan_box=267,2109,602,2207 size=700x205
2026-12-03 15:07:07 UTC  CROP  P37 P37_c01.jpg scan_box=13,432,460,1069 size=491x700 on=G03
2026-12-03 15:07:08 UTC  CROP  P38 P38_c01.jpg scan_box=0,788,316,1604 size=271x700 on=page.jpg
2026-12-03 15:10:08 UTC  CROP  P37 P37_c02.jpg scan_box=260,372,572,652 size=700x628 on=page.jpg
2026-12-03 15:10:08 UTC  CROP  P38 P38_c02.jpg scan_box=0,1260,320,1708 size=500x700 on=page.jpg
2026-12-03 15:12:05 UTC  READINGS  places=24 letters=24 seen_sha256=184ea221268ca6f5b89387032e11693886552ffbf892bac1ac743f8fd9d1b3df
2026-12-03 15:14:53 UTC  CROP  P13 P13_c02.jpg scan_box=1357,624,1494,686 size=700x317
2026-12-03 15:14:53 UTC  CROP  X01 X01_c01.jpg scan_box=1468,508,1659,580 size=700x264 on=G02
2026-12-03 15:15:53 UTC  CROP  X02 X02_c01.jpg scan_box=312,2184,819,2333 size=700x206 on=M01
2026-12-03 15:17:47 UTC  APPLY  places=24 changed=17 page_sha256=3536ac8cd62cdff023d7538e46fc103c365335f9113b8ca754f242bc5b6af949 answers_sha256=5e93f45ca5579da6fabeaab459a2dd16dd9dd98a7ee6fecd02516716cf0bf26b unknown_commands=0
2026-12-03 15:17:47 UTC  DONE  all conditions hold
```
