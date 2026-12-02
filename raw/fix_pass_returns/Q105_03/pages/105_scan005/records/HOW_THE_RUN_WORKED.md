# How the run worked: Q105_03_105_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_03_105_005

Page: cote 105, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:34 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=21
2026-12-02 11:37:10 UTC  CROP  P01 P01_c01.jpg scan_box=150,43,205,123 size=481x700
2026-12-02 11:37:11 UTC  CROP  P02 P02_c01.jpg scan_box=315,120,404,194 size=700x582
2026-12-02 11:37:11 UTC  CROP  P04 P04_c01.jpg scan_box=74,434,164,531 size=649x700
2026-12-02 11:37:11 UTC  CROP  P05 P05_c01.jpg scan_box=593,453,810,525 size=700x232
2026-12-02 11:37:11 UTC  CROP  P08 P08_c01.jpg scan_box=238,776,411,851 size=700x303
2026-12-02 11:37:11 UTC  CROP  P09 P09_c01.jpg scan_box=826,762,932,837 size=700x495
2026-12-02 11:37:12 UTC  CROP  P13 P13_c01.jpg scan_box=509,1046,773,1224 size=700x472
2026-12-02 11:37:12 UTC  CROP  P13 P13_c02.jpg scan_box=783,1003,1071,1120 size=700x284
2026-12-02 11:37:12 UTC  CROP  P15 P15_c01.jpg scan_box=993,1161,1155,1273 size=700x484
2026-12-02 11:37:12 UTC  CROP  P16 P16_c01.jpg scan_box=612,1582,756,1669 size=700x423
2026-12-02 11:37:12 UTC  CROP  P17 P17_c01.jpg scan_box=194,1720,268,1774 size=700x511
2026-12-02 11:37:12 UTC  CROP  P18 P18_c01.jpg scan_box=575,1657,828,1763 size=700x293
2026-12-02 11:37:13 UTC  CROP  P19 P19_c01.jpg scan_box=302,1819,388,1866 size=700x383
2026-12-02 11:37:13 UTC  CROP  P21 P21_c01.jpg scan_box=1048,2009,1199,2088 size=700x366
2026-12-02 11:37:13 UTC  CROP  P22 P22_c01.jpg scan_box=1050,111,1508,240 size=700x197 on=G01
2026-12-02 11:37:13 UTC  CROP  P22 P22_c02.jpg scan_box=1085,192,1494,427 size=700x402 on=G02
2026-12-02 11:37:13 UTC  CROP  P23 P23_c01.jpg scan_box=1054,423,1525,797 size=700x556 on=G02
2026-12-02 11:37:13 UTC  CROP  P23 P23_c02.jpg scan_box=1206,725,1509,1080 size=597x700 on=G04
2026-12-02 11:38:18 UTC  READINGS  places=16 letters=29 seen_sha256=b9c7dd35417fba32c78ea2b6bbed4cb048418a51c269ad796490b6125dc9c7e3
2026-12-02 11:39:21 UTC  CROP  P07 P07_c01.jpg scan_box=254,626,409,707 size=700x366
2026-12-02 11:39:21 UTC  CROP  P22 P22_c03.jpg scan_box=1350,151,1510,238 size=700x381 on=G01
2026-12-02 11:40:36 UTC  CROP  X01 X01_c01.jpg scan_box=675,87,828,188 size=700x462 on=G01
2026-12-02 11:41:57 UTC  APPLY  places=16 changed=6 page_sha256=189c1d18a61e8c1d55e9bd5fa42ae1fdf68944775289ec9806dd9e266dc92065 answers_sha256=107f5968815de535200c371f42701528122ba35cad63723c8a4870fa6a7b310c unknown_commands=0
2026-12-02 11:41:57 UTC  DONE  all conditions hold
2026-12-02 12:06:14 UTC  DONE  all conditions hold
```
