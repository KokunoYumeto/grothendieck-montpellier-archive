# How the run worked: Q34_07_34_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_07_34_097

Page: cote 34, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 15:11:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 6 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 26 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:18 UTC  PLACES  places=30 pictures=8 his=0 placed_by_map=39
2026-12-03 15:05:05 UTC  CROP  P01 P01_c01.jpg scan_box=347,38,707,146 size=700x210
2026-12-03 15:05:05 UTC  CROP  P02 P02_c01.jpg scan_box=830,18,1657,100 size=700x69
2026-12-03 15:05:05 UTC  CROP  P03 P03_c01.jpg scan_box=1199,198,1594,330 size=700x234
2026-12-03 15:05:05 UTC  CROP  P04 P04_c01.jpg scan_box=682,401,1240,475 size=700x93
2026-12-03 15:05:06 UTC  CROP  P05 P05_c01.jpg scan_box=1353,520,1630,600 size=700x202
2026-12-03 15:05:06 UTC  CROP  P06 P06_c01.jpg scan_box=1036,589,1353,663 size=700x163
2026-12-03 15:05:06 UTC  CROP  P08 P08_c01.jpg scan_box=969,662,1502,771 size=700x143
2026-12-03 15:05:07 UTC  CROP  P10 P10_c01.jpg scan_box=1278,735,1658,823 size=700x162
2026-12-03 15:05:07 UTC  CROP  P11 P11_c01.jpg scan_box=609,819,990,910 size=700x167
2026-12-03 15:05:07 UTC  CROP  P14 P14_c01.jpg scan_box=561,955,878,1051 size=700x212
2026-12-03 15:05:07 UTC  CROP  P15 P15_c01.jpg scan_box=849,925,1190,1058 size=700x273
2026-12-03 15:05:07 UTC  CROP  P16 P16_c01.jpg scan_box=301,1067,414,1154 size=700x539
2026-12-03 15:05:08 UTC  CROP  P17 P17_c01.jpg scan_box=482,1065,608,1137 size=700x400
2026-12-03 15:05:08 UTC  CROP  P18 P18_c01.jpg scan_box=1386,1041,1578,1117 size=700x277
2026-12-03 15:05:08 UTC  CROP  P19 P19_c01.jpg scan_box=722,1145,953,1224 size=700x239
2026-12-03 15:05:08 UTC  CROP  P20 P20_c01.jpg scan_box=651,1238,1099,1391 size=700x239
2026-12-03 15:05:33 UTC  CROP  P02 P02_c02.jpg scan_box=1262,16,1659,93 size=700x136
2026-12-03 15:05:33 UTC  CROP  P06 P06_c02.jpg scan_box=966,634,1656,681 size=700x48 on=G03
2026-12-03 15:05:33 UTC  CROP  P21 P21_c01.jpg scan_box=300,1355,390,1422 size=700x521
2026-12-03 15:05:33 UTC  CROP  P22 P22_c01.jpg scan_box=1046,1402,1171,1468 size=700x370
2026-12-03 15:05:33 UTC  CROP  P27 P27_c01.jpg scan_box=1253,1576,1330,1635 size=700x536
2026-12-03 15:05:33 UTC  CROP  P30 P30_c01.jpg scan_box=454,1722,645,1812 size=700x330
2026-12-03 15:05:34 UTC  CROP  P33 P33_c01.jpg scan_box=543,1802,944,1939 size=700x239
2026-12-03 15:05:34 UTC  CROP  P34 P34_c01.jpg scan_box=1037,1844,1615,1920 size=700x92
2026-12-03 15:05:34 UTC  CROP  P35 P35_c01.jpg scan_box=1099,1894,1250,1984 size=700x417
2026-12-03 15:05:34 UTC  CROP  P36 P36_c01.jpg scan_box=1301,1878,1609,1967 size=700x202
2026-12-03 15:05:34 UTC  CROP  P37 P37_c01.jpg scan_box=777,2017,890,2101 size=700x520
2026-12-03 15:05:35 UTC  CROP  P38 P38_c01.jpg scan_box=477,2072,678,2133 size=700x212
2026-12-03 15:05:35 UTC  CROP  P39 P39_c01.jpg scan_box=690,2070,854,2128 size=700x248
2026-12-03 15:05:35 UTC  CROP  P40 P40_c01.jpg scan_box=19,475,327,863 size=556x700
2026-12-03 15:05:35 UTC  CROP  P41 P41_c01.jpg scan_box=43,688,314,853 size=700x426
2026-12-03 15:05:35 UTC  CROP  P42 P42_c01.jpg scan_box=26,485,316,702 size=700x524
2026-12-03 15:05:35 UTC  CROP  X01 X01_c01.jpg scan_box=319,919,422,992 size=700x496 on=G04
2026-12-03 15:07:45 UTC  READINGS  places=30 letters=58 seen_sha256=d91f44c34e08b828478bce98e1209a66ec0fbe51034ce74323d6e6695ef4a7a1
2026-12-03 15:09:41 UTC  CROP  X02 X02_c01.jpg scan_box=1530,2010,1648,2086 size=700x451 on=G07
2026-12-03 15:11:30 UTC  APPLY  places=30 changed=5 page_sha256=ed3f17079b89a34ea9467d4267fbe83707c21bdc612cb46ec0d7ad73dafb81f9 answers_sha256=d7a9c892585be92e9d6a46d0df81bfeed1173ab8f6975c0ec92fd32db3a5fa29 unknown_commands=0
2026-12-03 15:11:30 UTC  DONE  all conditions hold
```
