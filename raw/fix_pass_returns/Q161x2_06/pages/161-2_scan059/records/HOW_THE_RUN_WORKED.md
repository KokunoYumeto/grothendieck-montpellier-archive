# How the run worked: Q161x2_06_161-2_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_06_161-2_059

Page: cote 161-2, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:47 UTC  PLACES  places=30 pictures=8 his=0 placed_by_map=49
2026-12-02 08:22:22 UTC  CROP  P01 P01_c01.jpg scan_box=282,303,607,357 size=700x116
2026-12-02 08:22:22 UTC  CROP  P04 P04_c01.jpg scan_box=1095,445,1239,499 size=700x262
2026-12-02 08:22:22 UTC  CROP  P08 P08_c01.jpg scan_box=577,651,760,703 size=700x199
2026-12-02 08:22:22 UTC  CROP  P09 P09_c01.jpg scan_box=806,714,981,786 size=700x288
2026-12-02 08:22:22 UTC  CROP  P10 P10_c01.jpg scan_box=1080,757,1159,805 size=700x425
2026-12-02 08:22:23 UTC  CROP  P11 P11_c01.jpg scan_box=513,824,607,888 size=700x477
2026-12-02 08:22:23 UTC  CROP  P13 P13_c01.jpg scan_box=1131,869,1294,939 size=700x301
2026-12-02 08:22:23 UTC  CROP  P15 P15_c01.jpg scan_box=859,1088,1132,1150 size=700x159
2026-12-02 08:22:23 UTC  CROP  P17 P17_c01.jpg scan_box=1563,1098,1635,1152 size=700x525
2026-12-02 08:22:23 UTC  CROP  P19 P19_c01.jpg scan_box=167,1288,240,1427 size=368x700
2026-12-02 08:22:23 UTC  CROP  P24 P24_c01.jpg scan_box=1171,1530,1249,1575 size=700x404
2026-12-02 08:22:24 UTC  CROP  P25 P25_c01.jpg scan_box=279,1586,373,1653 size=700x499
2026-12-02 08:22:24 UTC  CROP  P27 P27_c01.jpg scan_box=693,1769,1351,1864 size=700x101
2026-12-02 08:22:24 UTC  CROP  P29 P29_c01.jpg scan_box=1299,1927,1403,1988 size=700x411
2026-12-02 08:22:24 UTC  CROP  P30 P30_c01.jpg scan_box=222,1960,403,2029 size=700x267
2026-12-02 08:22:24 UTC  CROP  P33 P33_c01.jpg scan_box=395,2060,681,2127 size=700x164
2026-12-02 08:22:24 UTC  CROP  P34 P34_c01.jpg scan_box=260,2245,379,2300 size=700x324 on=G07
2026-12-02 08:22:25 UTC  CROP  P39 P39_c01.jpg scan_box=147,2454,940,2550 size=700x85 on=G08
2026-12-02 08:22:25 UTC  CROP  P41 P41_c01.jpg scan_box=732,2583,1181,2653 size=700x109
2026-12-02 08:22:25 UTC  CROP  P42 P42_c01.jpg scan_box=566,2657,688,2707 size=700x287
2026-12-02 08:22:25 UTC  CROP  P43 P43_c01.jpg scan_box=952,2629,1076,2698 size=700x390
2026-12-02 08:22:25 UTC  CROP  P44 P44_c01.jpg scan_box=142,2687,567,2750 size=700x104
2026-12-02 08:22:25 UTC  CROP  P44 P44_c02.jpg scan_box=583,2686,1237,2749 size=700x67
2026-12-02 08:22:26 UTC  CROP  P46 P46_c01.jpg scan_box=560,2738,739,2791 size=700x207
2026-12-02 08:22:26 UTC  CROP  P47 P47_c01.jpg scan_box=777,2743,959,2801 size=700x223
2026-12-02 08:22:26 UTC  CROP  P48 P48_c01.jpg scan_box=1426,2740,1661,2790 size=700x149
2026-12-02 08:22:26 UTC  CROP  P49 P49_c01.jpg scan_box=949,2769,1313,2809 size=700x77
2026-12-02 08:22:26 UTC  CROP  P50 P50_c01.jpg scan_box=8,1251,278,1648 size=476x700
2026-12-02 08:22:27 UTC  CROP  P50 P50_c02.jpg scan_box=8,1635,291,2023 size=511x700
2026-12-02 08:22:27 UTC  CROP  X01 X01_c01.jpg scan_box=1262,1999,1400,2061 size=700x314 on=G06
2026-12-02 08:23:06 UTC  CROP  P39 P39_c02.jpg scan_box=168,2506,492,2559 size=700x115 on=G08
2026-12-02 08:23:06 UTC  CROP  P50 P50_c03.jpg scan_box=8,1458,318,1851 size=552x700
2026-12-02 08:24:48 UTC  READINGS  places=30 letters=59 seen_sha256=819a4ca540da3b89ef4bc8dcc992151e3e2b5c296db91c1d4cb6bf301cca3951
2026-12-02 08:25:51 UTC  CROP  P45 P45_c01.jpg scan_box=145,2742,271,2802 size=700x333
2026-12-02 08:25:51 UTC  CROP  X02 X02_c01.jpg scan_box=724,2455,837,2516 size=700x378 on=G08
2026-12-02 08:28:54 UTC  APPLY  places=30 changed=12 page_sha256=bcdd7d2baf91907ef343d12de0af843db8744993d8ca17168ab9b3d8a8ecbbe4 answers_sha256=49f518ea761bd4ea1893bfeeba1a532143a07d0825de65b79d0990f6b15a2c37 unknown_commands=1
2026-12-02 08:28:54 UTC  DONE  all conditions hold
2026-12-02 08:29:06 UTC  APPLY  places=30 changed=12 page_sha256=53af542db3042a1d3c67d505703d888ad99956f1281de0d6dad3c6ebd3c16b23 answers_sha256=49f518ea761bd4ea1893bfeeba1a532143a07d0825de65b79d0990f6b15a2c37 unknown_commands=0
2026-12-02 08:29:07 UTC  DONE  all conditions hold
2026-12-02 08:56:34 UTC  DONE  all conditions hold
2026-12-02 08:59:50 UTC  DONE  all conditions hold
```
