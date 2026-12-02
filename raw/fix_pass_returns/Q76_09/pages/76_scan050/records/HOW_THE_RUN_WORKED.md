# How the run worked: Q76_09_76_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_09_76_050

Page: cote 76, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 10:02:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:49 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=33
2026-12-02 09:28:32 UTC  CROP  P01 P01_c01.jpg scan_box=536,243,791,345 size=700x280
2026-12-02 09:28:32 UTC  CROP  P02 P02_c01.jpg scan_box=383,333,496,404 size=700x440
2026-12-02 09:28:32 UTC  CROP  P03 P03_c01.jpg scan_box=1187,445,1360,529 size=700x340
2026-12-02 09:28:32 UTC  CROP  P04 P04_c01.jpg scan_box=1447,453,1558,531 size=700x492
2026-12-02 09:28:33 UTC  CROP  P05 P05_c01.jpg scan_box=340,534,438,613 size=700x564
2026-12-02 09:28:33 UTC  CROP  P06 P06_c01.jpg scan_box=860,581,1546,640 size=700x60
2026-12-02 09:28:33 UTC  CROP  P06 P06_c02.jpg scan_box=1377,519,1543,628 size=700x460
2026-12-02 09:28:33 UTC  CROP  P08 P08_c01.jpg scan_box=651,694,1223,784 size=700x110
2026-12-02 09:28:33 UTC  CROP  P09 P09_c01.jpg scan_box=999,758,1257,831 size=700x198
2026-12-02 09:28:34 UTC  CROP  P10 P10_c01.jpg scan_box=946,871,1104,941 size=700x310
2026-12-02 09:28:34 UTC  CROP  P11 P11_c01.jpg scan_box=1043,957,1136,1022 size=700x489
2026-12-02 09:28:34 UTC  CROP  P12 P12_c01.jpg scan_box=248,1062,339,1136 size=700x569
2026-12-02 09:28:34 UTC  CROP  P13 P13_c01.jpg scan_box=811,1051,1051,1134 size=700x242
2026-12-02 09:28:34 UTC  CROP  P14 P14_c01.jpg scan_box=1114,1051,1335,1131 size=700x253
2026-12-02 09:28:35 UTC  CROP  P16 P16_c01.jpg scan_box=927,1198,1029,1294 size=700x659
2026-12-02 09:28:35 UTC  CROP  P18 P18_c01.jpg scan_box=637,1344,738,1423 size=700x548
2026-12-02 09:29:03 UTC  CROP  P19 P19_c01.jpg scan_box=790,1460,1561,1533 size=700x66
2026-12-02 09:29:04 UTC  CROP  P20 P20_c01.jpg scan_box=709,1502,806,1579 size=700x556
2026-12-02 09:29:04 UTC  CROP  P21 P21_c01.jpg scan_box=250,1661,506,1721 size=700x164
2026-12-02 09:29:04 UTC  CROP  P22 P22_c01.jpg scan_box=714,1657,811,1748 size=700x657
2026-12-02 09:29:04 UTC  CROP  P23 P23_c01.jpg scan_box=300,1745,543,1895 size=700x432
2026-12-02 09:29:04 UTC  CROP  P24 P24_c01.jpg scan_box=294,1917,521,1999 size=700x253
2026-12-02 09:29:04 UTC  CROP  P25 P25_c01.jpg scan_box=295,2002,471,2087 size=700x338
2026-12-02 09:29:05 UTC  CROP  P26 P26_c01.jpg scan_box=808,1977,1003,2053 size=700x273
2026-12-02 09:29:05 UTC  CROP  P27 P27_c01.jpg scan_box=923,2028,1464,2101 size=700x94
2026-12-02 09:29:05 UTC  CROP  P28 P28_c01.jpg scan_box=891,2160,1218,2255 size=700x203
2026-12-02 09:29:05 UTC  CROP  P30 P30_c01.jpg scan_box=448,2221,894,2315 size=700x148
2026-12-02 09:29:05 UTC  CROP  P31 P31_c01.jpg scan_box=497,2218,877,2305 size=700x160
2026-12-02 09:29:05 UTC  CROP  P32 P32_c01.jpg scan_box=1327,2218,1621,2306 size=700x210
2026-12-02 09:29:06 UTC  CROP  P33 P33_c01.jpg scan_box=301,2302,420,2351 size=700x288
2026-12-02 09:29:06 UTC  CROP  P34 P34_c01.jpg scan_box=52,1626,270,2368 size=206x700 on=page.jpg
2026-12-02 09:29:06 UTC  CROP  P34 P34_c02.jpg scan_box=120,1115,290,1655 size=220x700 on=page.jpg
2026-12-02 09:29:45 UTC  CROP  P32 P32_c02.jpg scan_box=1391,2264,1558,2326 size=700x260
2026-12-02 09:29:45 UTC  CROP  P34 P34_c03.jpg scan_box=28,1477,253,1881 size=390x700 on=page.jpg
2026-12-02 09:31:33 UTC  READINGS  places=30 letters=60 seen_sha256=4b9bac5c92a0ef1272febd1c422dccb981c9e814e54f35258b26852862bdd09c
2026-12-02 09:33:02 UTC  CROP  P02 P02_c02.jpg scan_box=737,340,869,425 size=700x451
2026-12-02 09:33:02 UTC  CROP  P25 P25_c02.jpg scan_box=1429,1910,1595,2000 size=700x380
2026-12-02 09:36:48 UTC  APPLY  places=30 changed=5 page_sha256=b69ab423983bc0fcb8e41f5e3092d150f926ab51a849f0a7b7ec9cf14504fc00 answers_sha256=8268ba97e08d3c806f5a8a88bac0b14975769c2c039f8de21f41338380d2ff14 unknown_commands=0
2026-12-02 09:36:48 UTC  DONE  all conditions hold
2026-12-02 10:00:25 UTC  APPLY  places=30 changed=6 page_sha256=3a88b16bb7dc76817f9ef070e6e7c9c81a6fa4d837521836507c6fba1fee62b0 answers_sha256=609a06c7da842138f97ccd1d23468305209a46b213bad1057b90a475d1c4f3d5 unknown_commands=0
2026-12-02 10:00:25 UTC  DONE  all conditions hold
2026-12-02 10:02:07 UTC  DONE  all conditions hold
```
