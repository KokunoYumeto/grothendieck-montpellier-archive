# How the run worked: Q161x3_04_161-3_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_04_161-3_021

Page: cote 161-3, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: P10 (none (G01 x1.00)).

## The log

```
2026-12-02 08:33:13 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=48
2026-12-02 08:41:04 UTC  CROP  P01 P01_c01.jpg scan_box=729,52,831,120 size=700x467
2026-12-02 08:41:04 UTC  CROP  P02 P02_c01.jpg scan_box=835,48,1113,129 size=700x204
2026-12-02 08:41:05 UTC  CROP  P05 P05_c01.jpg scan_box=1341,108,1675,169 size=700x128
2026-12-02 08:41:05 UTC  CROP  P07 P07_c01.jpg scan_box=636,173,892,243 size=700x191
2026-12-02 08:41:05 UTC  CROP  P08 P08_c01.jpg scan_box=628,247,845,313 size=700x213
2026-12-02 08:41:05 UTC  CROP  P12 P12_c01.jpg scan_box=1565,280,1711,348 size=700x326
2026-12-02 08:41:05 UTC  CROP  P13 P13_c01.jpg scan_box=633,347,1043,436 size=700x152
2026-12-02 08:41:06 UTC  CROP  P13 P13_c02.jpg scan_box=1254,334,1451,394 size=700x213
2026-12-02 08:41:06 UTC  CROP  P18 P18_c01.jpg scan_box=825,594,1127,692 size=700x227 on=G02
2026-12-02 08:41:06 UTC  CROP  P22 P22_c01.jpg scan_box=752,676,866,755 size=700x485
2026-12-02 08:41:06 UTC  CROP  P24 P24_c01.jpg scan_box=1112,715,1206,815 size=658x700
2026-12-02 08:41:06 UTC  CROP  P25 P25_c01.jpg scan_box=203,888,380,972 size=700x332
2026-12-02 08:41:06 UTC  CROP  P26 P26_c01.jpg scan_box=394,866,559,950 size=700x356
2026-12-02 08:41:06 UTC  CROP  P29 P29_c01.jpg scan_box=296,1092,524,1189 size=700x298
2026-12-02 08:41:07 UTC  CROP  P30 P30_c01.jpg scan_box=846,1053,965,1137 size=700x494
2026-12-02 08:41:07 UTC  CROP  P31 P31_c01.jpg scan_box=705,1122,988,1209 size=700x215
2026-12-02 08:41:47 UTC  CROP  P34 P34_c01.jpg scan_box=488,1220,985,1328 size=700x152
2026-12-02 08:41:47 UTC  CROP  P35 P35_c01.jpg scan_box=1180,1145,1447,1251 size=700x278
2026-12-02 08:41:47 UTC  CROP  P35 P35_c02.jpg scan_box=1440,1129,1715,1259 size=700x331
2026-12-02 08:41:47 UTC  CROP  P36 P36_c01.jpg scan_box=204,1313,672,1453 size=700x209
2026-12-02 08:41:47 UTC  CROP  P36 P36_c02.jpg scan_box=681,1281,1338,1392 size=700x118
2026-12-02 08:41:48 UTC  CROP  P38 P38_c01.jpg scan_box=441,1502,871,1602 size=700x163
2026-12-02 08:41:48 UTC  CROP  P38 P38_c02.jpg scan_box=1188,1495,1717,1658 size=700x216
2026-12-02 08:41:48 UTC  CROP  P40 P40_c01.jpg scan_box=483,1692,868,1833 size=700x256
2026-12-02 08:41:48 UTC  CROP  P40 P40_c02.jpg scan_box=884,1725,1092,1801 size=700x256
2026-12-02 08:41:48 UTC  CROP  P40 P40_c03.jpg scan_box=1358,1698,1689,1780 size=700x173
2026-12-02 08:41:48 UTC  CROP  P41 P41_c01.jpg scan_box=1007,1947,1077,2016 size=700x690
2026-12-02 08:41:49 UTC  CROP  P42 P42_c01.jpg scan_box=1410,1878,1616,1985 size=700x364
2026-12-02 08:41:49 UTC  CROP  P43 P43_c01.jpg scan_box=1585,1898,1642,1980 size=487x700
2026-12-02 08:41:49 UTC  CROP  P44 P44_c01.jpg scan_box=820,1984,1318,2095 size=700x156
2026-12-02 08:41:49 UTC  CROP  P45 P45_c01.jpg scan_box=1334,1987,1671,2064 size=700x160
2026-12-02 08:41:49 UTC  CROP  P47 P47_c01.jpg scan_box=517,2069,603,2140 size=700x578
2026-12-02 08:43:41 UTC  READINGS  places=31 letters=61 seen_sha256=d485777c955e7b3b12263ef0318072784e0d0f09438b6f4f29d7befa069a5bf4
2026-12-02 08:45:55 UTC  CROP  P38 P38_c03.jpg scan_box=1109,1417,1470,1508 size=700x176
2026-12-02 08:45:55 UTC  CROP  X01 X01_c01.jpg scan_box=187,1186,306,1270 size=700x494 on=G03
2026-12-02 08:45:55 UTC  CROP  P39 P39_c01.jpg scan_box=204,1673,622,1749 size=700x127
2026-12-02 08:45:56 UTC  CROP  P39 P39_c02.jpg scan_box=471,1676,623,1745 size=700x318
2026-12-02 08:49:24 UTC  APPLY  places=31 changed=15 page_sha256=acd062285f208de87e2921591e6da68b06428733ec59596cf3265d785cf2637a answers_sha256=ecec68e9e9d2e9e94e08b66bea211ab8b94c1818fd2942e2aae5e4467a996f68 unknown_commands=0
2026-12-02 08:49:24 UTC  DONE  all conditions hold
2026-12-02 09:18:13 UTC  DONE  all conditions hold
```
