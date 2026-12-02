# How the run worked: Q91_01_91_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_01_91_007

Page: cote 91, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 13:02:54 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=28
2026-12-02 13:04:56 UTC  CROP  P03 P03_c01.jpg scan_box=381,173,448,237 size=700x669
2026-12-02 13:04:56 UTC  CROP  P04 P04_c01.jpg scan_box=1058,169,1297,243 size=700x217
2026-12-02 13:04:57 UTC  CROP  P06 P06_c01.jpg scan_box=1026,247,1110,316 size=700x575
2026-12-02 13:04:57 UTC  CROP  P08 P08_c01.jpg scan_box=979,332,1075,411 size=700x576
2026-12-02 13:04:58 UTC  CROP  P10 P10_c01.jpg scan_box=941,427,1189,497 size=700x198
2026-12-02 13:04:58 UTC  CROP  P14 P14_c01.jpg scan_box=922,528,1146,586 size=700x181
2026-12-02 13:04:59 UTC  CROP  P16 P16_c01.jpg scan_box=1398,665,1503,729 size=700x427
2026-12-02 13:04:59 UTC  CROP  P19 P19_c01.jpg scan_box=300,890,605,978 size=700x202
2026-12-02 13:05:00 UTC  CROP  P20 P20_c01.jpg scan_box=609,899,684,977 size=673x700
2026-12-02 13:05:00 UTC  CROP  P21 P21_c01.jpg scan_box=698,900,1075,965 size=700x121
2026-12-02 13:05:00 UTC  CROP  P23 P23_c01.jpg scan_box=958,979,1078,1058 size=700x461
2026-12-02 13:05:01 UTC  CROP  P24 P24_c01.jpg scan_box=1210,976,1322,1044 size=700x425
2026-12-02 13:05:01 UTC  CROP  P25 P25_c01.jpg scan_box=568,1297,896,1371 size=700x158
2026-12-02 13:05:01 UTC  CROP  P26 P26_c01.jpg scan_box=1252,1283,1484,1337 size=700x163
2026-12-02 13:05:02 UTC  CROP  P27 P27_c01.jpg scan_box=281,1361,582,1440 size=700x184
2026-12-02 13:05:02 UTC  CROP  P28 P28_c01.jpg scan_box=670,1822,1035,1953 size=700x251
2026-12-02 13:05:03 UTC  CROP  P29 P29_c01.jpg scan_box=29,1027,251,1144 size=700x369 on=G03
2026-12-02 13:06:42 UTC  CROP  P04 P04_c02.jpg scan_box=659,98,1147,183 size=700x122
2026-12-02 13:07:33 UTC  READINGS  places=17 letters=32 seen_sha256=f72815c9782e5a6986ac0680447fd7cdd30fb855e27c0f5e21c2d3c5b15ad2e7
2026-12-02 13:09:03 UTC  CROP  P04 P04_c03.jpg scan_box=1179,12,1337,79 size=700x297
2026-12-02 13:12:35 UTC  APPLY  places=17 changed=14 page_sha256=0713a195ddd615a71be854276d09c44c3fff8094fc2c68b9db73edf47a8c517a answers_sha256=73c5d806f090e1abf5a58cce9ae872929b23b1d7ce5f58ce8bffa2afbe21e5a9 unknown_commands=0
2026-12-02 13:12:35 UTC  DONE  all conditions hold
2026-12-02 13:27:14 UTC  DONE  all conditions hold
```
