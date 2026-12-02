# How the run worked: Q161x2_10_161-2_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_10_161-2_090

Page: cote 161-2, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:30 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-02 08:38:54 UTC  CROP  P01 P01_c01.jpg scan_box=201,77,378,157 size=700x316
2026-12-02 08:38:54 UTC  CROP  P02 P02_c01.jpg scan_box=379,85,594,157 size=700x234
2026-12-02 08:38:55 UTC  CROP  P03 P03_c01.jpg scan_box=404,136,896,232 size=700x137
2026-12-02 08:38:55 UTC  CROP  P03 P03_c02.jpg scan_box=1014,130,1362,226 size=700x193
2026-12-02 08:38:55 UTC  CROP  P04 P04_c01.jpg scan_box=981,250,1163,398 size=700x569
2026-12-02 08:38:55 UTC  CROP  P07 P07_c01.jpg scan_box=667,490,874,579 size=700x301
2026-12-02 08:38:55 UTC  CROP  P08 P08_c01.jpg scan_box=687,571,949,639 size=700x182
2026-12-02 08:38:56 UTC  CROP  P09 P09_c01.jpg scan_box=682,620,873,673 size=700x194
2026-12-02 08:38:56 UTC  CROP  P10 P10_c01.jpg scan_box=263,672,458,746 size=700x266
2026-12-02 08:38:56 UTC  CROP  P13 P13_c01.jpg scan_box=1309,809,1421,882 size=700x456
2026-12-02 08:38:56 UTC  CROP  P14 P14_c01.jpg scan_box=776,888,994,958 size=700x225
2026-12-02 08:38:56 UTC  CROP  P15 P15_c01.jpg scan_box=990,880,1084,953 size=700x544
2026-12-02 08:38:57 UTC  CROP  P16 P16_c01.jpg scan_box=838,964,990,1020 size=700x258
2026-12-02 08:38:57 UTC  CROP  P18 P18_c01.jpg scan_box=171,1123,222,1198 size=476x700
2026-12-02 08:38:57 UTC  CROP  P19 P19_c01.jpg scan_box=905,1128,1109,1206 size=700x268
2026-12-02 08:40:21 UTC  READINGS  places=14 letters=26 seen_sha256=7c6deb4ddbf7320cc7f315c5b1b411b859ae13bb8ad751f940d64479f84de237
2026-12-02 08:41:39 UTC  CROP  X01 X01_c01.jpg scan_box=1275,528,1430,611 size=700x375 on=G02
2026-12-02 08:41:39 UTC  CROP  X02 X02_c01.jpg scan_box=1438,871,1545,942 size=700x464 on=G04
2026-12-02 08:42:41 UTC  APPLY  places=14 changed=2 page_sha256=f86b6af0fe8d6c423dcd20646913762208718b0e34b749348755a74fdd8cfac8 answers_sha256=7b001d14e5560cfbc20455565121c9cf824aa6228f4ced8344200adc40ce23a3 unknown_commands=0
2026-12-02 08:42:41 UTC  DONE  all conditions hold
2026-12-02 09:03:38 UTC  DONE  all conditions hold
```
