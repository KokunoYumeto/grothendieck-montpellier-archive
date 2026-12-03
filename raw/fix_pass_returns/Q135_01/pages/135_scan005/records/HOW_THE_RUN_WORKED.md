# How the run worked: Q135_01_135_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_01_135_005

Page: cote 135, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 08:24:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:14:15 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=24
2026-12-03 08:15:15 UTC  CROP  P02 P02_c01.jpg scan_box=888,52,994,127 size=700x495
2026-12-03 08:15:15 UTC  CROP  P04 P04_c01.jpg scan_box=1023,383,1142,474 size=700x535
2026-12-03 08:15:15 UTC  CROP  P05 P05_c01.jpg scan_box=1150,484,1391,549 size=700x189
2026-12-03 08:15:15 UTC  CROP  P08 P08_c01.jpg scan_box=1258,590,1411,656 size=700x302
2026-12-03 08:15:15 UTC  CROP  P09 P09_c01.jpg scan_box=459,669,521,764 size=457x700
2026-12-03 08:15:15 UTC  CROP  P11 P11_c01.jpg scan_box=1342,765,1678,868 size=700x215 on=G03
2026-12-03 08:15:16 UTC  CROP  P12 P12_c01.jpg scan_box=914,807,1212,911 size=700x244
2026-12-03 08:15:16 UTC  CROP  P13 P13_c01.jpg scan_box=1318,867,1564,947 size=700x228
2026-12-03 08:15:16 UTC  CROP  P13 P13_c02.jpg scan_box=262,961,514,1038 size=700x214
2026-12-03 08:15:16 UTC  CROP  P14 P14_c01.jpg scan_box=1023,936,1237,1035 size=700x324
2026-12-03 08:15:16 UTC  CROP  P14 P14_c02.jpg scan_box=1224,933,1452,1028 size=700x292
2026-12-03 08:15:16 UTC  CROP  P15 P15_c01.jpg scan_box=1531,933,1658,1003 size=700x386
2026-12-03 08:15:17 UTC  CROP  P16 P16_c01.jpg scan_box=982,1010,1650,1126 size=700x122
2026-12-03 08:15:17 UTC  CROP  P16 P16_c02.jpg scan_box=490,1052,986,1124 size=700x102
2026-12-03 08:15:17 UTC  CROP  P17 P17_c01.jpg scan_box=637,1193,725,1268 size=700x597
2026-12-03 08:15:17 UTC  CROP  P19 P19_c01.jpg scan_box=687,1414,839,1506 size=700x424
2026-12-03 08:15:17 UTC  CROP  P20 P20_c01.jpg scan_box=556,1586,769,1639 size=700x174
2026-12-03 08:15:17 UTC  CROP  P21 P21_c01.jpg scan_box=532,1636,703,1714 size=700x319
2026-12-03 08:15:18 UTC  CROP  P22 P22_c01.jpg scan_box=586,1790,773,1887 size=700x363
2026-12-03 08:15:18 UTC  CROP  P23 P23_c01.jpg scan_box=713,1888,787,1925 size=700x350
2026-12-03 08:15:18 UTC  CROP  P24 P24_c01.jpg scan_box=902,2022,1001,2093 size=700x502
2026-12-03 08:15:18 UTC  CROP  P24 P24_c02.jpg scan_box=1137,1944,1518,2096 size=700x279
2026-12-03 08:16:21 UTC  READINGS  places=18 letters=33 seen_sha256=0b5082ca52ebe432d292ee60fca17af4abf32809bc8bccb79a555fdd91f8cbfd
2026-12-03 08:24:11 UTC  APPLY  places=18 changed=6 page_sha256=dc261f4745ca4d007317aa218cf8a54cbad4a4ff7d33a24160f83f15f7adb5f7 answers_sha256=00096c3369908ac4be5c44f094fa744105d553f8aac41c9ab5de72a28f6d02e0 unknown_commands=0
2026-12-03 08:24:11 UTC  DONE  all conditions hold
```
