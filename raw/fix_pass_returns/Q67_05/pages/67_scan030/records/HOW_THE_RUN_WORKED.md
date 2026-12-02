# How the run worked: Q67_05_67_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_05_67_030

Page: cote 67, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:41:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:56 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=25
2026-12-02 12:08:03 UTC  CROP  P01 P01_c01.jpg scan_box=170,128,266,258 size=517x700
2026-12-02 12:08:03 UTC  CROP  P03 P03_c01.jpg scan_box=1301,213,1455,282 size=700x314
2026-12-02 12:08:03 UTC  CROP  P05 P05_c01.jpg scan_box=189,491,415,562 size=700x220
2026-12-02 12:08:03 UTC  CROP  P06 P06_c01.jpg scan_box=1139,418,1482,515 size=700x198
2026-12-02 12:08:03 UTC  CROP  P08 P08_c01.jpg scan_box=928,551,1138,637 size=700x287
2026-12-02 12:08:04 UTC  CROP  P13 P13_c01.jpg scan_box=558,1674,868,1819 size=700x327
2026-12-02 12:08:04 UTC  CROP  P14 P14_c01.jpg scan_box=1092,1801,1801,1904 size=700x102
2026-12-02 12:08:04 UTC  CROP  P16 P16_c01.jpg scan_box=839,1963,1039,2039 size=700x266
2026-12-02 12:08:04 UTC  CROP  P18 P18_c01.jpg scan_box=542,2074,725,2190 size=700x444
2026-12-02 12:08:04 UTC  CROP  P19 P19_c01.jpg scan_box=1618,2052,1751,2114 size=700x326
2026-12-02 12:08:04 UTC  CROP  P20 P20_c01.jpg scan_box=385,2216,517,2308 size=700x488
2026-12-02 12:08:05 UTC  CROP  P21 P21_c01.jpg scan_box=1207,2112,1487,2264 size=700x380
2026-12-02 12:08:05 UTC  CROP  P22 P22_c01.jpg scan_box=976,2397,1278,2493 size=700x223
2026-12-02 12:08:05 UTC  CROP  P23 P23_c01.jpg scan_box=1388,2738,1682,2818 size=700x190
2026-12-02 12:08:05 UTC  CROP  P24 P24_c01.jpg scan_box=466,2846,573,2939 size=700x608
2026-12-02 12:08:05 UTC  CROP  P25 P25_c01.jpg scan_box=1210,2820,1829,2930 size=700x124
2026-12-02 12:08:06 UTC  CROP  P26 P26_c01.jpg scan_box=1647,185,2199,506 size=700x407 on=G01
2026-12-02 12:08:06 UTC  CROP  P26 P26_c02.jpg scan_box=1660,448,2220,670 size=700x278 on=G01
2026-12-02 12:09:32 UTC  CROP  P16 P16_c02.jpg scan_box=543,1963,846,2047 size=700x194
2026-12-02 12:09:32 UTC  CROP  P26 P26_c03.jpg scan_box=1964,284,2184,381 size=700x309 on=G01
2026-12-02 12:10:14 UTC  READINGS  places=18 letters=36 seen_sha256=90b641880d44d46fdc281d2df685d97416e2c7847880237818bccbf5af32578b
2026-12-02 12:12:09 UTC  CROP  P15 P15_c01.jpg scan_box=437,1894,568,2048 size=595x700
2026-12-02 12:14:13 UTC  APPLY  places=18 changed=9 page_sha256=73ec5dadb649591e89cd67a21d585104a95809c4c84739c2f3686bfd80a25370 answers_sha256=2287a63fe7edcf60604a06cbdd78c6bf4ac8269cc9fdbe3a3d9cb6ba9f509f29 unknown_commands=0
2026-12-02 12:14:13 UTC  DONE  all conditions hold
2026-12-02 12:41:34 UTC  DONE  all conditions hold
```
