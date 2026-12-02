# How the run worked: Q62_14_62_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_14_62_034

Page: cote 62, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:48 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-02 12:46:05 UTC  CROP  P01 P01_c01.jpg scan_box=782,57,1111,130 size=700x155
2026-12-02 12:46:06 UTC  CROP  P04 P04_c01.jpg scan_box=462,140,801,216 size=700x157
2026-12-02 12:46:06 UTC  CROP  P06 P06_c01.jpg scan_box=884,259,986,327 size=700x467
2026-12-02 12:46:06 UTC  CROP  P08 P08_c01.jpg scan_box=1144,222,1614,327 size=700x156
2026-12-02 12:46:06 UTC  CROP  P09 P09_c01.jpg scan_box=580,369,657,435 size=700x600
2026-12-02 12:46:07 UTC  CROP  P13 P13_c01.jpg scan_box=1030,455,1216,529 size=700x278
2026-12-02 12:46:07 UTC  CROP  P14 P14_c01.jpg scan_box=183,532,367,621 size=700x339
2026-12-02 12:46:07 UTC  CROP  P15 P15_c01.jpg scan_box=678,636,851,703 size=700x271
2026-12-02 12:46:08 UTC  CROP  P16 P16_c01.jpg scan_box=1387,710,1567,790 size=700x311
2026-12-02 12:46:08 UTC  CROP  P21 P21_c01.jpg scan_box=1117,1128,1379,1226 size=700x262
2026-12-02 12:46:08 UTC  CROP  P22 P22_c01.jpg scan_box=337,1499,599,1605 size=700x283
2026-12-02 12:46:08 UTC  CROP  P23 P23_c01.jpg scan_box=1279,1466,1496,1537 size=700x229
2026-12-02 12:47:09 UTC  READINGS  places=12 letters=23 seen_sha256=58d9de7b0f25cf7ee7611341bbbef246b7f3fc9a5ad4ccc15911bab6988e9584
2026-12-02 12:48:15 UTC  CROP  P15 P15_c02.jpg scan_box=515,632,874,722 size=700x175
2026-12-02 12:48:15 UTC  CROP  P21 P21_c02.jpg scan_box=229,1266,504,1359 size=700x237
2026-12-02 12:49:20 UTC  CROP  P17 P17_c01.jpg scan_box=368,455,530,538 size=700x359
2026-12-02 12:49:43 UTC  CROP  P18 P18_c01.jpg scan_box=1007,933,1143,1016 size=700x427 on=G03
2026-12-02 12:51:06 UTC  APPLY  places=12 changed=7 page_sha256=c81875deb5c2797efcfc987f367fea7547a85e269aabb4cb673eee1d7826a7a2 answers_sha256=844f106734b9611e7a87482e916e32c52942bae2f4e9555bcaedaa19f28be848 unknown_commands=0
2026-12-02 12:51:06 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
