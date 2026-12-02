# How the run worked: Q43_04_43_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_04_43_192

Page: cote 43, scan 192. Written by tools/done.py from out/progress.log, 2026-12-02 09:30:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:59 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=26
2026-12-02 09:05:47 UTC  CROP  P02 P02_c01.jpg scan_box=629,65,900,122 size=700x147
2026-12-02 09:05:47 UTC  CROP  P03 P03_c01.jpg scan_box=622,152,1098,221 size=700x101
2026-12-02 09:05:47 UTC  CROP  P04 P04_c01.jpg scan_box=292,250,508,307 size=700x185
2026-12-02 09:05:47 UTC  CROP  P05 P05_c01.jpg scan_box=1233,219,1645,307 size=700x150
2026-12-02 09:05:48 UTC  CROP  P05 P05_c02.jpg scan_box=882,288,1292,387 size=700x169
2026-12-02 09:05:48 UTC  CROP  P06 P06_c01.jpg scan_box=523,409,788,476 size=700x177
2026-12-02 09:05:48 UTC  CROP  P07 P07_c01.jpg scan_box=1269,574,1475,637 size=700x214
2026-12-02 09:05:48 UTC  CROP  P10 P10_c01.jpg scan_box=1104,649,1359,721 size=700x198
2026-12-02 09:05:48 UTC  CROP  P11 P11_c01.jpg scan_box=366,758,457,826 size=700x523
2026-12-02 09:05:48 UTC  CROP  P12 P12_c01.jpg scan_box=498,751,937,835 size=700x134
2026-12-02 09:05:49 UTC  CROP  P13 P13_c01.jpg scan_box=1158,765,1377,828 size=700x201
2026-12-02 09:05:49 UTC  CROP  P14 P14_c01.jpg scan_box=1416,765,1629,833 size=700x223
2026-12-02 09:05:49 UTC  CROP  P16 P16_c01.jpg scan_box=1236,946,1640,1020 size=700x128
2026-12-02 09:05:49 UTC  CROP  P17 P17_c01.jpg scan_box=1177,1063,1644,1134 size=700x106
2026-12-02 09:05:49 UTC  CROP  P18 P18_c01.jpg scan_box=1380,1124,1662,1206 size=700x204
2026-12-02 09:05:49 UTC  CROP  P18 P18_c02.jpg scan_box=398,1247,1083,1320 size=700x75
2026-12-02 09:05:50 UTC  CROP  P19 P19_c01.jpg scan_box=1067,1422,1614,1516 size=700x120
2026-12-02 09:05:50 UTC  CROP  P20 P20_c01.jpg scan_box=1097,1531,1577,1618 size=700x127
2026-12-02 09:05:50 UTC  CROP  P21 P21_c01.jpg scan_box=679,1638,759,1721 size=675x700
2026-12-02 09:05:50 UTC  CROP  P22 P22_c01.jpg scan_box=920,1707,1026,1788 size=700x535
2026-12-02 09:05:50 UTC  CROP  P23 P23_c01.jpg scan_box=1132,1673,1491,1782 size=700x213
2026-12-02 09:05:50 UTC  CROP  P24 P24_c01.jpg scan_box=1481,1777,1629,1888 size=700x525
2026-12-02 09:05:51 UTC  CROP  P25 P25_c01.jpg scan_box=421,1908,627,1998 size=700x306
2026-12-02 09:05:51 UTC  CROP  P26 P26_c01.jpg scan_box=919,2007,1329,2081 size=700x126
2026-12-02 09:05:51 UTC  CROP  P28 P28_c01.jpg scan_box=1586,1269,1686,1427 size=443x700 on=page.jpg
2026-12-02 09:05:51 UTC  CROP  P29 P29_c01.jpg scan_box=15,1858,463,2111 size=700x395 on=page.jpg
2026-12-02 09:07:36 UTC  CROP  P09 P09_c01.jpg scan_box=453,667,557,726 size=700x397
2026-12-02 09:07:36 UTC  CROP  P12 P12_c02.jpg scan_box=721,762,787,819 size=700x605
2026-12-02 09:07:36 UTC  CROP  P26 P26_c02.jpg scan_box=888,2008,1561,2083 size=700x78
2026-12-02 09:07:36 UTC  CROP  P27 P27_c01.jpg scan_box=54,335,403,488 size=700x307 on=G02
2026-12-02 09:08:35 UTC  READINGS  places=27 letters=52 seen_sha256=52eab105c2b3844902b580023b6f3967d735b2b23c9ee3c46902d98a0ebbb314
2026-12-02 09:11:10 UTC  CROP  X01 X01_c01.jpg scan_box=606,498,794,560 size=700x231 on=G02
2026-12-02 09:11:10 UTC  CROP  X02 X02_c01.jpg scan_box=603,663,813,721 size=700x193 on=G03
2026-12-02 09:13:37 UTC  APPLY  places=27 changed=15 page_sha256=4a77ed691cf0f3cdd0ce7fc5e2e4bab539e878b0f33ae5477e158702f22d98e3 answers_sha256=80f64c631e8eebd4e3ea06e8af35f533489239e69daf914cd51197bbb44ce4dc unknown_commands=0
2026-12-02 09:13:38 UTC  DONE  all conditions hold
2026-12-02 09:30:47 UTC  DONE  all conditions hold
```
