# How the run worked: P79_16_79_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_16_79_200

Page: cote 79, scan 200. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: X01 (none (G05 x0.91)).

## The log

```
2026-12-02 08:09:01 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=18
2026-12-02 08:10:14 UTC  CROP  P01 P01_c01.jpg scan_box=332,30,607,126 size=700x244
2026-12-02 08:10:15 UTC  CROP  P02 P02_c01.jpg scan_box=542,131,948,234 size=700x178
2026-12-02 08:10:15 UTC  CROP  P02 P02_c02.jpg scan_box=968,124,1249,217 size=700x232
2026-12-02 08:10:15 UTC  CROP  P04 P04_c01.jpg scan_box=675,266,1096,361 size=700x158
2026-12-02 08:10:15 UTC  CROP  P05 P05_c01.jpg scan_box=804,377,873,431 size=700x548
2026-12-02 08:10:15 UTC  CROP  P06 P06_c01.jpg scan_box=664,441,1019,531 size=700x177
2026-12-02 08:10:15 UTC  CROP  P07 P07_c01.jpg scan_box=1449,455,1530,508 size=700x458
2026-12-02 08:10:15 UTC  CROP  P08 P08_c01.jpg scan_box=307,544,822,658 size=700x155
2026-12-02 08:10:16 UTC  CROP  P09 P09_c01.jpg scan_box=620,663,792,844 size=665x700
2026-12-02 08:10:16 UTC  CROP  P09 P09_c02.jpg scan_box=793,659,1048,757 size=700x269
2026-12-02 08:10:16 UTC  CROP  P11 P11_c01.jpg scan_box=1129,802,1376,885 size=700x235
2026-12-02 08:10:16 UTC  CROP  P12 P12_c01.jpg scan_box=767,1015,1054,1101 size=700x210
2026-12-02 08:10:16 UTC  CROP  P12 P12_c02.jpg scan_box=893,1087,1413,1224 size=700x184
2026-12-02 08:10:16 UTC  CROP  P12 P12_c03.jpg scan_box=1001,1207,1453,1346 size=700x215
2026-12-02 08:10:16 UTC  CROP  P13 P13_c01.jpg scan_box=932,1424,1132,1498 size=700x259
2026-12-02 08:10:17 UTC  CROP  P13 P13_c02.jpg scan_box=884,1528,1193,1607 size=700x179
2026-12-02 08:10:17 UTC  CROP  P13 P13_c03.jpg scan_box=843,1637,1221,1747 size=700x204
2026-12-02 08:10:17 UTC  CROP  P14 P14_c01.jpg scan_box=1237,1695,1656,1772 size=700x129
2026-12-02 08:10:17 UTC  CROP  P16 P16_c01.jpg scan_box=1225,1884,1539,1968 size=700x187
2026-12-02 08:10:17 UTC  CROP  P16 P16_c02.jpg scan_box=845,1913,1065,1985 size=700x229
2026-12-02 08:10:17 UTC  CROP  P16 P16_c03.jpg scan_box=844,1973,1197,2094 size=700x240
2026-12-02 08:10:17 UTC  CROP  P17 P17_c01.jpg scan_box=585,2085,1079,2191 size=700x150
2026-12-02 08:10:18 UTC  CROP  P18 P18_c01.jpg scan_box=570,2201,973,2298 size=700x168
2026-12-02 08:10:18 UTC  CROP  P18 P18_c02.jpg scan_box=1015,2170,1618,2306 size=700x158
2026-12-02 08:10:18 UTC  CROP  P20 P20_c01.jpg scan_box=34,1442,328,1752 size=664x700
2026-12-02 08:10:18 UTC  CROP  P20 P20_c02.jpg scan_box=29,1655,429,2232 size=485x700
2026-12-02 08:11:27 UTC  READINGS  places=18 letters=35 seen_sha256=affa96f9c45178bc5cf4214e31343588b7e5a8e4721b5261fd16a2d721728b1c
2026-12-02 08:14:46 UTC  APPLY  places=18 changed=13 page_sha256=986b3d3efa0de51b90bfd446f3acf0362fed1606292f5f24eef73955a49b3ebe answers_sha256=5584c0bdfa75d4a3b30b530955798ccf82729cdaf0baf2569d30abb5e9812aac unknown_commands=0
2026-12-02 08:14:46 UTC  DONE  all conditions hold
2026-12-02 08:36:16 UTC  DONE  all conditions hold
```
