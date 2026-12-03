# How the run worked: Q57_36_57_272

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_36_57_272

Page: cote 57, scan 272. Written by tools/done.py from out/progress.log, 2026-12-03 12:33:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:11:52 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=28
2026-12-03 12:13:30 UTC  CROP  P01 P01_c01.jpg scan_box=564,120,653,200 size=700x629
2026-12-03 12:13:30 UTC  CROP  P02 P02_c01.jpg scan_box=251,215,347,268 size=700x386
2026-12-03 12:13:30 UTC  CROP  P03 P03_c01.jpg scan_box=967,323,1315,408 size=700x171
2026-12-03 12:13:31 UTC  CROP  P04 P04_c01.jpg scan_box=214,433,356,513 size=700x394
2026-12-03 12:13:31 UTC  CROP  P05 P05_c01.jpg scan_box=349,438,518,506 size=700x282
2026-12-03 12:13:31 UTC  CROP  P06 P06_c01.jpg scan_box=986,1039,1527,1160 size=700x157 on=G03
2026-12-03 12:13:32 UTC  CROP  P06 P06_c02.jpg scan_box=326,1172,977,1331 size=700x171 on=G04
2026-12-03 12:13:32 UTC  CROP  P08 P08_c01.jpg scan_box=900,616,1387,681 size=700x93
2026-12-03 12:13:33 UTC  CROP  P09 P09_c01.jpg scan_box=285,707,409,783 size=700x429
2026-12-03 12:13:33 UTC  CROP  P10 P10_c01.jpg scan_box=540,707,690,782 size=700x350
2026-12-03 12:13:33 UTC  CROP  P11 P11_c01.jpg scan_box=699,714,761,788 size=586x700
2026-12-03 12:13:34 UTC  CROP  P12 P12_c01.jpg scan_box=775,704,1001,784 size=700x248
2026-12-03 12:13:34 UTC  CROP  P13 P13_c01.jpg scan_box=1007,695,1244,768 size=700x216
2026-12-03 12:13:34 UTC  CROP  P14 P14_c01.jpg scan_box=1251,691,1418,759 size=700x285 on=G02
2026-12-03 12:13:35 UTC  CROP  P15 P15_c01.jpg scan_box=710,787,1134,871 size=700x139
2026-12-03 12:13:35 UTC  CROP  P16 P16_c01.jpg scan_box=470,870,907,956 size=700x138
2026-12-03 12:13:36 UTC  CROP  P18 P18_c01.jpg scan_box=894,1360,1430,1460 size=700x131
2026-12-03 12:13:36 UTC  CROP  P19 P19_c01.jpg scan_box=1465,1344,1577,1435 size=700x569
2026-12-03 12:13:36 UTC  CROP  P20 P20_c01.jpg scan_box=901,1462,1040,1543 size=700x408
2026-12-03 12:13:37 UTC  CROP  P21 P21_c01.jpg scan_box=1057,1551,1472,1635 size=700x142
2026-12-03 12:13:37 UTC  CROP  P22 P22_c01.jpg scan_box=377,1638,541,1708 size=700x299
2026-12-03 12:13:38 UTC  CROP  P24 P24_c01.jpg scan_box=1163,1687,1249,1760 size=700x594
2026-12-03 12:13:38 UTC  CROP  P27 P27_c01.jpg scan_box=888,1989,1433,2056 size=700x86
2026-12-03 12:13:38 UTC  CROP  P28 P28_c01.jpg scan_box=1435,2056,1662,2126 size=700x216
2026-12-03 12:13:39 UTC  CROP  P29 P29_c01.jpg scan_box=692,417,793,505 size=700x610 on=G01
2026-12-03 12:13:39 UTC  CROP  P30 P30_c01.jpg scan_box=7,1456,384,1943 size=542x700 on=page.jpg
2026-12-03 12:15:57 UTC  CROP  P21 P21_c02.jpg scan_box=1360,1540,1464,1645 size=693x700
2026-12-03 12:15:58 UTC  CROP  P30 P30_c02.jpg scan_box=232,1601,365,1723 size=700x642 on=page.jpg
2026-12-03 12:17:36 UTC  READINGS  places=26 letters=50 seen_sha256=fe20389dc4f685d5f214487a8b4884f6daf9ac6786a04412eb50cae466f293cb
2026-12-03 12:20:28 UTC  CROP  X01 X01_c01.jpg scan_box=945,1687,1170,1783 size=700x299 on=G05
2026-12-03 12:20:28 UTC  CROP  X02 X02_c01.jpg scan_box=393,1776,724,1864 size=700x186 on=G06
2026-12-03 12:20:29 UTC  CROP  X03 X03_c01.jpg scan_box=634,2068,899,2128 size=700x158 on=G06
2026-12-03 12:20:29 UTC  CROP  P28 P28_c02.jpg scan_box=1291,2064,1548,2126 size=700x169
2026-12-03 12:28:19 UTC  APPLY  places=26 changed=23 page_sha256=9592413828f4ff6e24a0cae13ec0c35421fad7a6af51a265cbc8813974a172e9 answers_sha256=f8baa4162c4d50e69e8d035bb145e41af26bf1a52c1f651daa6f5abe34d6ff4c unknown_commands=0
2026-12-03 12:28:19 UTC  DONE  all conditions hold
2026-12-03 12:33:32 UTC  DONE  all conditions hold
```
