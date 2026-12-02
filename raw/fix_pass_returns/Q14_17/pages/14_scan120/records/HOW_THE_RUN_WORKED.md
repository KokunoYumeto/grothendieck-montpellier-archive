# How the run worked: Q14_17_14_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_17_14_120

Page: cote 14, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 13:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:49 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=22
2026-12-02 13:12:20 UTC  CROP  P03 P03_c01.jpg scan_box=262,477,587,564 size=700x187
2026-12-02 13:12:20 UTC  CROP  P04 P04_c01.jpg scan_box=359,603,470,684 size=700x511
2026-12-02 13:12:20 UTC  CROP  P05 P05_c01.jpg scan_box=155,699,322,813 size=700x478
2026-12-02 13:12:20 UTC  CROP  P06 P06_c01.jpg scan_box=252,704,497,800 size=700x274
2026-12-02 13:12:21 UTC  CROP  P07 P07_c01.jpg scan_box=1094,687,1232,769 size=700x416
2026-12-02 13:12:21 UTC  CROP  P09 P09_c01.jpg scan_box=519,999,648,1072 size=700x396
2026-12-02 13:12:21 UTC  CROP  P10 P10_c01.jpg scan_box=319,1053,877,1165 size=700x141
2026-12-02 13:12:21 UTC  CROP  P10 P10_c02.jpg scan_box=849,1013,1352,1124 size=700x154
2026-12-02 13:12:21 UTC  CROP  P11 P11_c01.jpg scan_box=1254,1079,1488,1162 size=700x248
2026-12-02 13:12:22 UTC  CROP  P13 P13_c01.jpg scan_box=367,1404,614,1495 size=700x258
2026-12-02 13:12:22 UTC  CROP  P17 P17_c01.jpg scan_box=349,1947,509,2038 size=700x398
2026-12-02 13:12:22 UTC  CROP  P20 P20_c01.jpg scan_box=1262,1974,1363,2061 size=700x603
2026-12-02 13:12:22 UTC  CROP  P21 P21_c01.jpg scan_box=658,2055,944,2140 size=700x208 on=page.jpg
2026-12-02 13:12:23 UTC  CROP  P24 P24_c01.jpg scan_box=11,2048,129,2140 size=700x546 on=page.jpg
2026-12-02 13:14:46 UTC  READINGS  places=14 letters=28 seen_sha256=37095bef64ccde4513d9685e3f3bb8b18025110aeaab8f83531a6e8eb212f4b4
2026-12-02 13:16:24 UTC  CROP  P05 P05_c02.jpg scan_box=1150,558,1607,661 size=700x158
2026-12-02 13:16:24 UTC  CROP  X01 X01_c01.jpg scan_box=1001,2040,1626,2140 size=700x112 on=page.jpg
2026-12-02 13:18:50 UTC  APPLY  places=14 changed=5 page_sha256=7f2550b26cede957c438d2d3daa06b07333d36775305e28ab730422b0319f4db answers_sha256=33d52328de7736c5dad48e8e6d4f416815365648ca871b5c60de336e17664506 unknown_commands=0
2026-12-02 13:18:50 UTC  DONE  all conditions hold
2026-12-02 13:47:56 UTC  DONE  all conditions hold
```
