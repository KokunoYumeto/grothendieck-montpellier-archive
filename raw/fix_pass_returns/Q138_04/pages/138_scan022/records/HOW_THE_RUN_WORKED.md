# How the run worked: Q138_04_138_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_04_138_022

Page: cote 138, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:08 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=19
2026-12-02 12:44:32 UTC  CROP  P01 P01_c01.jpg scan_box=154,41,273,129 size=700x518
2026-12-02 12:44:32 UTC  CROP  P03 P03_c01.jpg scan_box=994,54,1312,180 size=700x277
2026-12-02 12:44:32 UTC  CROP  P04 P04_c01.jpg scan_box=799,166,1354,242 size=700x96
2026-12-02 12:44:32 UTC  CROP  P04 P04_c02.jpg scan_box=811,218,1094,349 size=700x324
2026-12-02 12:44:33 UTC  CROP  P05 P05_c01.jpg scan_box=715,568,1369,676 size=700x116
2026-12-02 12:44:33 UTC  CROP  P05 P05_c02.jpg scan_box=1370,565,1666,681 size=700x274
2026-12-02 12:44:33 UTC  CROP  P05 P05_c03.jpg scan_box=398,680,710,838 size=700x354
2026-12-02 12:44:34 UTC  CROP  P06 P06_c01.jpg scan_box=503,862,648,954 size=700x444
2026-12-02 12:44:34 UTC  CROP  P07 P07_c01.jpg scan_box=889,712,1442,807 size=700x120
2026-12-02 12:44:34 UTC  CROP  P08 P08_c01.jpg scan_box=946,813,1242,880 size=700x158
2026-12-02 12:44:34 UTC  CROP  P09 P09_c01.jpg scan_box=456,1183,781,1395 size=700x457
2026-12-02 12:44:35 UTC  CROP  P09 P09_c02.jpg scan_box=826,990,1251,1127 size=700x226
2026-12-02 12:44:35 UTC  CROP  P10 P10_c01.jpg scan_box=306,1364,648,1481 size=700x239
2026-12-02 12:44:35 UTC  CROP  P12 P12_c01.jpg scan_box=640,1508,953,1635 size=700x284
2026-12-02 12:44:35 UTC  CROP  P12 P12_c02.jpg scan_box=660,1624,1067,1712 size=700x151
2026-12-02 12:44:35 UTC  CROP  P13 P13_c01.jpg scan_box=253,1735,678,1839 size=700x171
2026-12-02 12:44:36 UTC  CROP  P14 P14_c01.jpg scan_box=738,1792,918,1937 size=700x564
2026-12-02 12:44:36 UTC  CROP  P14 P14_c02.jpg scan_box=996,1800,1206,1925 size=700x417
2026-12-02 12:44:36 UTC  CROP  P15 P15_c01.jpg scan_box=374,1952,492,2026 size=700x439
2026-12-02 12:44:36 UTC  CROP  P16 P16_c01.jpg scan_box=350,2004,642,2123 size=700x285
2026-12-02 12:44:37 UTC  CROP  P17 P17_c01.jpg scan_box=1211,1925,1565,2047 size=700x241
2026-12-02 12:44:37 UTC  CROP  P18 P18_c01.jpg scan_box=938,2085,1097,2190 size=700x462
2026-12-02 12:44:37 UTC  CROP  P18 P18_c02.jpg scan_box=1150,2069,1609,2193 size=700x189
2026-12-02 12:44:37 UTC  CROP  P19 P19_c01.jpg scan_box=394,2155,724,2260 size=700x223
2026-12-02 12:46:55 UTC  CROP  P04 P04_c03.jpg scan_box=807,166,905,227 size=700x436
2026-12-02 12:46:57 UTC  READINGS  places=17 letters=34 seen_sha256=a9bb652b13b09a0cde2f2ea784e9915646a80205ecb9831a1864827ecb25d413
2026-12-02 12:50:12 UTC  APPLY  places=17 changed=7 page_sha256=39e1d00200b67aab11e5126c47972763f21cdde828f7e3f2649ed81c52e77ed3 answers_sha256=ea0b4fa725052c743774286dce50c3c91ab396d52754ea0ca2cfeff00bcff446 unknown_commands=0
2026-12-02 12:50:12 UTC  DONE  all conditions hold
2026-12-02 13:10:00 UTC  READINGS  places=17 letters=34 seen_sha256=cfd27539efcfc5433c74f844c242012d5c8e05106f067a6d363211619e43153a
2026-12-02 13:10:00 UTC  APPLY  places=17 changed=7 page_sha256=39e1d00200b67aab11e5126c47972763f21cdde828f7e3f2649ed81c52e77ed3 answers_sha256=ea0b4fa725052c743774286dce50c3c91ab396d52754ea0ca2cfeff00bcff446 unknown_commands=0
2026-12-02 13:10:01 UTC  DONE  all conditions hold
2026-12-02 13:15:29 UTC  DONE  all conditions hold
```
