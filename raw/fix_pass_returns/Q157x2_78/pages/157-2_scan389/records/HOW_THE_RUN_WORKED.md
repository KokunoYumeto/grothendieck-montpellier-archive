# How the run worked: Q157x2_78_157-2_389

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_78_157-2_389

Page: cote 157-2, scan 389. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:10 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=23
2026-12-03 15:59:33 UTC  CROP  P01 P01_c01.jpg scan_box=489,95,814,176 size=700x174
2026-12-03 15:59:33 UTC  CROP  P02 P02_c01.jpg scan_box=1485,146,1612,212 size=700x364
2026-12-03 15:59:33 UTC  CROP  P05 P05_c01.jpg scan_box=1171,441,1319,527 size=700x407
2026-12-03 15:59:34 UTC  CROP  P07 P07_c01.jpg scan_box=889,545,1505,645 size=700x114
2026-12-03 15:59:34 UTC  CROP  P09 P09_c01.jpg scan_box=793,740,1146,863 size=700x244
2026-12-03 15:59:34 UTC  CROP  P10 P10_c01.jpg scan_box=1428,820,1528,880 size=700x420
2026-12-03 15:59:34 UTC  CROP  P11 P11_c01.jpg scan_box=1044,1013,1139,1086 size=700x538
2026-12-03 15:59:35 UTC  CROP  P12 P12_c01.jpg scan_box=497,1157,624,1268 size=700x612
2026-12-03 15:59:35 UTC  CROP  P13 P13_c01.jpg scan_box=541,1380,631,1465 size=700x661
2026-12-03 15:59:35 UTC  CROP  P14 P14_c01.jpg scan_box=430,1511,525,1595 size=700x619
2026-12-03 15:59:35 UTC  CROP  P19 P19_c01.jpg scan_box=278,2019,367,2082 size=700x496
2026-12-03 15:59:35 UTC  CROP  P20 P20_c01.jpg scan_box=509,1931,738,2072 size=700x431
2026-12-03 15:59:36 UTC  CROP  P21 P21_c01.jpg scan_box=734,2116,943,2222 size=700x355
2026-12-03 15:59:36 UTC  CROP  P23 P23_c01.jpg scan_box=1150,2093,1654,2165 size=700x100
2026-12-03 15:59:36 UTC  CROP  X01 X01_c01.jpg scan_box=1373,1755,1475,1817 size=700x425 on=G04
2026-12-03 16:02:33 UTC  READINGS  places=14 letters=14 seen_sha256=e85c8a0cf59d07d8b3b0009ced0ad9cd986547a38eb06dff7d478a63f2dde1b9
2026-12-03 16:06:09 UTC  CROP  P05 P05_c02.jpg scan_box=1512,625,1607,697 size=700x531 on=G02
2026-12-03 16:07:27 UTC  APPLY  places=14 changed=9 page_sha256=e1c692ba47736b8b13074877219b5605f662b31644d3d086ae90cadff5050f6a answers_sha256=e666d8911b95e85d67a1c14b7ff4df2f66cbbd7e827d23994c60b0b8c0a8e16a unknown_commands=0
2026-12-03 16:07:27 UTC  DONE  all conditions hold
2026-12-03 16:22:30 UTC  APPLY  places=14 changed=9 page_sha256=e1c692ba47736b8b13074877219b5605f662b31644d3d086ae90cadff5050f6a answers_sha256=084255e8a1b9b6cf88af6bad75d745402cf1da1dcca5c6b310e00f4f16132864 unknown_commands=0
2026-12-03 16:22:30 UTC  DONE  all conditions hold
2026-12-03 16:22:54 UTC  DONE  all conditions hold
```
