# How the run worked: P79_18_79_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_18_79_211

Page: cote 79, scan 211. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:54 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=34
2026-12-02 08:12:38 UTC  CROP  P05 P05_c01.jpg scan_box=496,305,559,377 size=612x700
2026-12-02 08:12:38 UTC  CROP  P01 P01_c01.jpg scan_box=625,69,932,142 size=700x166
2026-12-02 08:12:38 UTC  CROP  P02 P02_c01.jpg scan_box=1157,78,1273,136 size=700x350
2026-12-02 08:12:38 UTC  CROP  P03 P03_c01.jpg scan_box=1460,216,1549,289 size=700x574
2026-12-02 08:12:38 UTC  CROP  P04 P04_c01.jpg scan_box=308,309,374,395 size=537x700
2026-12-02 08:12:38 UTC  CROP  P07 P07_c01.jpg scan_box=1423,287,1509,367 size=700x651
2026-12-02 08:12:39 UTC  CROP  P09 P09_c01.jpg scan_box=1126,527,1434,609 size=700x186
2026-12-02 08:12:39 UTC  CROP  P10 P10_c01.jpg scan_box=1031,787,1591,884 size=700x121
2026-12-02 08:12:39 UTC  CROP  P11 P11_c01.jpg scan_box=450,1004,596,1127 size=700x590
2026-12-02 08:12:39 UTC  CROP  P11 P11_c02.jpg scan_box=852,1070,1145,1173 size=700x246
2026-12-02 08:12:39 UTC  CROP  P12 P12_c01.jpg scan_box=655,1175,901,1250 size=700x213
2026-12-02 08:12:39 UTC  CROP  P12 P12_c02.jpg scan_box=904,1153,1168,1239 size=700x228
2026-12-02 08:12:39 UTC  CROP  P13 P13_c01.jpg scan_box=1421,1138,1564,1210 size=700x352
2026-12-02 08:12:40 UTC  CROP  P14 P14_c01.jpg scan_box=604,1296,718,1364 size=700x418
2026-12-02 08:12:40 UTC  CROP  P16 P16_c01.jpg scan_box=494,1334,814,1428 size=700x206
2026-12-02 08:12:40 UTC  CROP  P17 P17_c01.jpg scan_box=672,1373,817,1486 size=700x546
2026-12-02 08:12:40 UTC  CROP  P18 P18_c01.jpg scan_box=895,1359,1047,1458 size=700x456
2026-12-02 08:12:40 UTC  CROP  P19 P19_c01.jpg scan_box=461,1476,727,1572 size=700x253
2026-12-02 08:12:40 UTC  CROP  P19 P19_c02.jpg scan_box=863,1475,1097,1555 size=700x239
2026-12-02 08:12:41 UTC  CROP  P21 P21_c01.jpg scan_box=622,1665,934,1773 size=700x242
2026-12-02 08:12:41 UTC  CROP  P21 P21_c02.jpg scan_box=1146,1613,1450,1727 size=700x262
2026-12-02 08:12:41 UTC  CROP  P22 P22_c01.jpg scan_box=956,1734,1056,1836 size=686x700
2026-12-02 08:12:41 UTC  CROP  P24 P24_c01.jpg scan_box=1221,1734,1652,1848 size=700x185
2026-12-02 08:12:41 UTC  CROP  P25 P25_c01.jpg scan_box=718,1920,1098,2014 size=700x173
2026-12-02 08:12:41 UTC  CROP  P26 P26_c01.jpg scan_box=1313,1890,1548,1979 size=700x265
2026-12-02 08:12:41 UTC  CROP  P27 P27_c01.jpg scan_box=813,1981,1156,2071 size=700x184
2026-12-02 08:12:42 UTC  CROP  P28 P28_c01.jpg scan_box=580,2068,1079,2172 size=700x146
2026-12-02 08:12:42 UTC  CROP  P29 P29_c01.jpg scan_box=831,2107,1504,2215 size=700x112
2026-12-02 08:12:42 UTC  CROP  P30 P30_c01.jpg scan_box=425,2192,530,2294 size=700x680
2026-12-02 08:12:42 UTC  CROP  P31 P31_c01.jpg scan_box=725,2188,827,2285 size=700x666
2026-12-02 08:12:42 UTC  CROP  P32 P32_c01.jpg scan_box=898,2185,1003,2268 size=700x553
2026-12-02 08:12:42 UTC  CROP  P33 P33_c01.jpg scan_box=1310,2162,1530,2259 size=700x309
2026-12-02 08:14:13 UTC  READINGS  places=28 letters=56 seen_sha256=c8ebd44d57bd1c236d9b7691992d88cea0c8e2e594e26a3f70ed5c34d5a41fad
2026-12-02 08:15:46 UTC  CROP  P03 P03_c02.jpg scan_box=1504,223,1548,264 size=700x652
2026-12-02 08:15:46 UTC  CROP  P24 P24_c02.jpg scan_box=1289,1764,1382,1837 size=700x549
2026-12-02 08:17:46 UTC  APPLY  places=28 changed=11 page_sha256=a2a8984f0bca1d52811746e3eb79dbf7038d03071bb73185fe48d1eb5a5f9efe answers_sha256=119e36cbf9211de510190075dcdf44fb981e0b22c5d19d0b772725be0671fe24 unknown_commands=0
2026-12-02 08:17:46 UTC  DONE  all conditions hold
2026-12-02 08:26:57 UTC  APPLY  places=28 changed=11 page_sha256=a2a8984f0bca1d52811746e3eb79dbf7038d03071bb73185fe48d1eb5a5f9efe answers_sha256=55c7623a811d0c780085fd87b31fceeeefe3cd0fe51bb2d73dd2dc8b85304d27 unknown_commands=0
2026-12-02 08:26:57 UTC  DONE  all conditions hold
2026-12-02 08:28:10 UTC  DONE  all conditions hold
```
