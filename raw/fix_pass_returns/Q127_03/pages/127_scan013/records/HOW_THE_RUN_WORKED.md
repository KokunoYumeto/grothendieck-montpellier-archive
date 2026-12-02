# How the run worked: Q127_03_127_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_03_127_013

Page: cote 127, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:39 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=26
2026-12-02 12:05:26 UTC  CROP  P01 P01_c01.jpg scan_box=480,42,556,122 size=665x700
2026-12-02 12:05:26 UTC  CROP  P02 P02_c01.jpg scan_box=669,43,938,144 size=700x263
2026-12-02 12:05:27 UTC  CROP  P04 P04_c01.jpg scan_box=269,221,312,297 size=396x700
2026-12-02 12:05:27 UTC  CROP  P05 P05_c01.jpg scan_box=712,194,822,290 size=700x611
2026-12-02 12:05:27 UTC  CROP  P06 P06_c01.jpg scan_box=813,174,1147,250 size=700x159
2026-12-02 12:05:27 UTC  CROP  P07 P07_c01.jpg scan_box=1268,234,1373,321 size=700x580
2026-12-02 12:05:27 UTC  CROP  P08 P08_c01.jpg scan_box=460,307,571,378 size=700x448
2026-12-02 12:05:27 UTC  CROP  P09 P09_c01.jpg scan_box=775,319,900,374 size=700x308
2026-12-02 12:05:27 UTC  CROP  P10 P10_c01.jpg scan_box=934,315,1018,374 size=700x492
2026-12-02 12:05:28 UTC  CROP  P12 P12_c01.jpg scan_box=1466,302,1641,371 size=700x276
2026-12-02 12:05:28 UTC  CROP  P14 P14_c01.jpg scan_box=338,443,518,531 size=700x342
2026-12-02 12:05:28 UTC  CROP  P18 P18_c01.jpg scan_box=494,513,631,616 size=700x526
2026-12-02 12:05:28 UTC  CROP  P20 P20_c01.jpg scan_box=1392,493,1614,549 size=700x177
2026-12-02 12:05:29 UTC  CROP  P21 P21_c01.jpg scan_box=671,589,744,674 size=601x700
2026-12-02 12:05:29 UTC  CROP  P22 P22_c01.jpg scan_box=777,526,850,627 size=506x700
2026-12-02 12:05:29 UTC  CROP  P23 P23_c01.jpg scan_box=872,588,1025,651 size=700x288
2026-12-02 12:05:29 UTC  CROP  P26 P26_c01.jpg scan_box=979,779,1099,842 size=700x368
2026-12-02 12:06:28 UTC  CROP  P22 P22_c02.jpg scan_box=702,613,743,671 size=495x700
2026-12-02 12:06:28 UTC  CROP  P26 P26_c02.jpg scan_box=969,765,1199,849 size=700x256
2026-12-02 12:07:19 UTC  READINGS  places=17 letters=32 seen_sha256=77333a8d847b8e7f151f7d6e675c89568a18749c027ca43adf8e2effdaf0abcf
2026-12-02 12:09:36 UTC  CROP  X01 X01_c01.jpg scan_box=1374,58,1541,147 size=700x373 on=G01
2026-12-02 12:10:55 UTC  APPLY  places=17 changed=10 page_sha256=fb86e9a6c8c43d9c44ac76ceb5eeb2bfde87a40df33d78c21dc2d214bc093f0d answers_sha256=f855550f2a985f5c01ae84243c31c3161b779f6503476cf4b011697306117059 unknown_commands=0
2026-12-02 12:10:55 UTC  DONE  all conditions hold
2026-12-02 12:41:41 UTC  DONE  all conditions hold
2026-12-02 12:48:06 UTC  DONE  all conditions hold
```
