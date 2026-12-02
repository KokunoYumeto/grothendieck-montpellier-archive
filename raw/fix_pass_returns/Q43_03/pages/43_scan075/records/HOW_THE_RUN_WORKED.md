# How the run worked: Q43_03_43_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_03_43_075

Page: cote 43, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:22 UTC  PLACES  places=27 pictures=8 his=0 placed_by_map=26
2026-12-02 09:15:34 UTC  CROP  P02 P02_c01.jpg scan_box=676,19,837,99 size=700x348
2026-12-02 09:15:34 UTC  CROP  P03 P03_c01.jpg scan_box=1052,18,1273,127 size=700x345
2026-12-02 09:15:34 UTC  CROP  P05 P05_c01.jpg scan_box=1105,136,1574,251 size=700x172
2026-12-02 09:15:34 UTC  CROP  P06 P06_c01.jpg scan_box=660,205,766,300 size=700x627
2026-12-02 09:15:34 UTC  CROP  P07 P07_c01.jpg scan_box=499,329,747,453 size=700x350
2026-12-02 09:15:34 UTC  CROP  P07 P07_c02.jpg scan_box=942,332,1056,429 size=700x596
2026-12-02 09:15:35 UTC  CROP  P09 P09_c01.jpg scan_box=485,446,635,527 size=700x378
2026-12-02 09:15:35 UTC  CROP  P10 P10_c01.jpg scan_box=318,563,404,620 size=700x464
2026-12-02 09:15:35 UTC  CROP  P11 P11_c01.jpg scan_box=1349,553,1656,635 size=700x187
2026-12-02 09:15:35 UTC  CROP  P12 P12_c01.jpg scan_box=532,831,635,927 size=700x652
2026-12-02 09:15:35 UTC  CROP  P12 P12_c02.jpg scan_box=539,957,633,1051 size=700x700
2026-12-02 09:15:35 UTC  CROP  P12 P12_c03.jpg scan_box=761,1096,923,1186 size=700x389
2026-12-02 09:15:35 UTC  CROP  P13 P13_c01.jpg scan_box=344,1255,714,1343 size=700x166
2026-12-02 09:15:36 UTC  CROP  P15 P15_c01.jpg scan_box=1430,1339,1600,1415 size=700x313
2026-12-02 09:15:36 UTC  CROP  P16 P16_c01.jpg scan_box=1183,1580,1624,1656 size=700x121
2026-12-02 09:15:36 UTC  CROP  P17 P17_c01.jpg scan_box=386,1687,755,1780 size=700x176
2026-12-02 09:15:36 UTC  CROP  P18 P18_c01.jpg scan_box=1294,1659,1591,1748 size=700x210
2026-12-02 09:15:36 UTC  CROP  P19 P19_c01.jpg scan_box=1422,1706,1541,1822 size=700x682 on=G05
2026-12-02 09:15:36 UTC  CROP  P20 P20_c01.jpg scan_box=1334,1829,1462,1915 size=700x470
2026-12-02 09:15:37 UTC  CROP  P21 P21_c01.jpg scan_box=1441,1830,1669,1932 size=700x313
2026-12-02 09:15:37 UTC  CROP  P22 P22_c01.jpg scan_box=1262,1956,1410,2031 size=700x355
2026-12-02 09:15:37 UTC  CROP  P24 P24_c01.jpg scan_box=438,2096,1069,2139 size=700x48
2026-12-02 09:15:37 UTC  CROP  P25 P25_c01.jpg scan_box=1210,2088,1346,2124 size=700x185
2026-12-02 09:15:37 UTC  CROP  P26 P26_c01.jpg scan_box=1441,2104,1603,2139 size=700x151
2026-12-02 09:15:37 UTC  CROP  P27 P27_c01.jpg scan_box=28,302,427,684 size=700x670
2026-12-02 09:15:37 UTC  CROP  P28 P28_c01.jpg scan_box=26,702,295,1006 size=619x700
2026-12-02 09:15:38 UTC  CROP  P29 P29_c01.jpg scan_box=14,1343,415,1840 size=565x700
2026-12-02 09:15:38 UTC  CROP  P30 P30_c01.jpg scan_box=1400,1170,1664,1389 size=700x581 on=G04
2026-12-02 09:15:38 UTC  CROP  P31 P31_c01.jpg scan_box=415,1899,1240,1998 size=700x84 on=G05
2026-12-02 09:16:38 UTC  READINGS  places=27 letters=52 seen_sha256=c1a3a44fbc36bab4ae7b719de5e220f88770a2c1c37b4262fed51a8fa89a9457
2026-12-02 09:17:54 UTC  CROP  P21 P21_c02.jpg scan_box=1008,1898,1666,1976 size=700x83
2026-12-02 09:17:55 UTC  CROP  P30 P30_c02.jpg scan_box=17,1338,415,1789 size=618x700 on=M02
2026-12-02 09:17:55 UTC  CROP  P31 P31_c02.jpg scan_box=3,1669,436,2075 size=700x656 on=page.jpg
2026-12-02 09:20:00 UTC  APPLY  places=27 changed=12 page_sha256=7b75aecc24a9d516d2729483fb3d4979b94580d7ecab6cd491e5e4541d0c922a answers_sha256=e0e75503a34ee00677ce5e0de7e88fa79f29f6da2793f199b501332ab827921c unknown_commands=0
2026-12-02 09:20:01 UTC  DONE  all conditions hold
2026-12-02 09:49:34 UTC  DONE  all conditions hold
```
