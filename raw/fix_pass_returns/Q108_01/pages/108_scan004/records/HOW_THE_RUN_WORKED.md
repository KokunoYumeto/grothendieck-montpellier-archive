# How the run worked: Q108_01_108_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q108_01_108_004

Page: cote 108, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:16 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 11:50:12 UTC  CROP  P01 P01_c01.jpg scan_box=796,49,1030,190 size=700x422
2026-12-02 11:50:12 UTC  CROP  P03 P03_c01.jpg scan_box=1367,181,1693,304 size=700x264
2026-12-02 11:50:13 UTC  CROP  P04 P04_c01.jpg scan_box=1332,416,1519,516 size=700x374
2026-12-02 11:50:13 UTC  CROP  P05 P05_c01.jpg scan_box=450,491,586,591 size=700x515
2026-12-02 11:50:13 UTC  CROP  P06 P06_c01.jpg scan_box=631,579,955,698 size=700x257
2026-12-02 11:50:14 UTC  CROP  P09 P09_c01.jpg scan_box=1097,671,1316,835 size=700x524
2026-12-02 11:50:14 UTC  CROP  P11 P11_c01.jpg scan_box=273,942,365,1018 size=700x578
2026-12-02 11:50:15 UTC  CROP  P12 P12_c01.jpg scan_box=134,1022,228,1096 size=700x551 on=G03
2026-12-02 11:50:15 UTC  CROP  P13 P13_c01.jpg scan_box=322,955,648,1072 size=700x251
2026-12-02 11:50:16 UTC  CROP  P14 P14_c01.jpg scan_box=112,1080,323,1173 size=700x309
2026-12-02 11:50:16 UTC  CROP  P15 P15_c01.jpg scan_box=469,1055,585,1138 size=700x501
2026-12-02 11:50:17 UTC  CROP  P16 P16_c01.jpg scan_box=193,1122,358,1223 size=700x428
2026-12-02 11:50:17 UTC  CROP  P18 P18_c01.jpg scan_box=354,1118,555,1206 size=700x306
2026-12-02 11:50:18 UTC  CROP  P20 P20_c01.jpg scan_box=168,1231,360,1334 size=700x376
2026-12-02 11:51:11 UTC  CROP  P21 P21_c01.jpg scan_box=1196,1140,1531,1210 size=700x146
2026-12-02 11:51:11 UTC  CROP  P22 P22_c01.jpg scan_box=1181,907,1534,1092 size=700x367
2026-12-02 11:51:12 UTC  CROP  P23 P23_c01.jpg scan_box=1146,2119,1440,2182 size=700x150 on=G05
2026-12-02 11:51:12 UTC  CROP  P23 P23_c02.jpg scan_box=756,1928,1209,2032 size=700x161 on=G05
2026-12-02 11:51:13 UTC  CROP  P24 P24_c01.jpg scan_box=512,1557,1017,1711 size=700x213 on=G04
2026-12-02 11:51:13 UTC  CROP  P25 P25_c01.jpg scan_box=33,1383,226,1470 size=700x316 on=G04
2026-12-02 11:51:13 UTC  CROP  P26 P26_c01.jpg scan_box=474,2165,568,2280 size=572x700
2026-12-02 11:51:14 UTC  CROP  X01 X01_c01.jpg scan_box=94,463,272,667 size=611x700 on=G01
2026-12-02 11:52:56 UTC  READINGS  places=20 letters=40 seen_sha256=f2d833bfc7bf41caa18cf6661e07e836a32abdbdf5991357f43f23bd7df25c78
2026-12-02 11:54:37 UTC  CROP  P23 P23_c03.jpg scan_box=642,1852,831,1966 size=700x422 on=G04
2026-12-02 11:54:52 UTC  CROP  P23 P23_c04.jpg scan_box=428,1856,596,1940 size=700x350 on=G04
2026-12-02 11:55:12 UTC  CROP  X02 X02_c01.jpg scan_box=296,960,655,1080 size=700x234 on=G03
2026-12-02 11:57:09 UTC  APPLY  places=20 changed=7 page_sha256=42920b2ca3a7fe11cb51f63737ada4e8e8b522773dc28de3598640cb513fc5e5 answers_sha256=2f04c108e4a3eaf2f3e2427a6b55e1a730e9c220a7c83f60b7d77843a7efd691 unknown_commands=0
2026-12-02 11:57:09 UTC  DONE  all conditions hold
2026-12-02 12:21:14 UTC  DONE  all conditions hold
```
