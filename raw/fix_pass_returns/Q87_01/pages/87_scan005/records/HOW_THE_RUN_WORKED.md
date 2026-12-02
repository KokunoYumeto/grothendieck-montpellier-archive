# How the run worked: Q87_01_87_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_01_87_005

Page: cote 87, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: P19 (none (G04 x0.93)).

## The log

```
2026-12-02 12:31:00 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=25
2026-12-02 12:32:23 UTC  CROP  P06 P06_c01.jpg scan_box=878,371,981,464 size=700x632
2026-12-02 12:32:23 UTC  CROP  P07 P07_c01.jpg scan_box=659,580,792,669 size=700x468
2026-12-02 12:32:23 UTC  CROP  P10 P10_c01.jpg scan_box=771,1024,983,1119 size=700x314
2026-12-02 12:32:24 UTC  CROP  P10 P10_c02.jpg scan_box=1030,1037,1247,1127 size=700x290
2026-12-02 12:32:24 UTC  CROP  P13 P13_c01.jpg scan_box=761,1326,1182,1466 size=700x233
2026-12-02 12:32:24 UTC  CROP  P14 P14_c01.jpg scan_box=1223,1335,1379,1459 size=700x556
2026-12-02 12:32:24 UTC  CROP  P15 P15_c01.jpg scan_box=1293,1408,1515,1504 size=700x303
2026-12-02 12:32:25 UTC  CROP  P17 P17_c01.jpg scan_box=916,1594,1024,1674 size=700x519
2026-12-02 12:32:25 UTC  CROP  P18 P18_c01.jpg scan_box=1283,1600,1411,1690 size=700x492
2026-12-02 12:32:25 UTC  CROP  P20 P20_c01.jpg scan_box=788,1661,1120,1818 size=700x331
2026-12-02 12:32:25 UTC  CROP  P20 P20_c02.jpg scan_box=1091,1659,1588,1802 size=700x201
2026-12-02 12:32:25 UTC  CROP  P23 P23_c01.jpg scan_box=676,1902,902,1994 size=700x285
2026-12-02 12:32:26 UTC  CROP  P24 P24_c01.jpg scan_box=1460,1915,1598,1996 size=700x411
2026-12-02 12:32:26 UTC  CROP  P24 P24_c02.jpg scan_box=307,2027,500,2108 size=700x294
2026-12-02 12:32:26 UTC  CROP  P25 P25_c01.jpg scan_box=312,2062,749,2196 size=700x215
2026-12-02 12:32:26 UTC  CROP  P25 P25_c02.jpg scan_box=729,2085,1094,2191 size=700x203
2026-12-02 12:34:22 UTC  READINGS  places=14 letters=27 seen_sha256=779341f5710474653bf185dbb06797783d6c8eb33b2931e171919f0b724bea03
2026-12-02 12:36:51 UTC  APPLY  places=14 changed=6 page_sha256=4dd787658f0998eb98eca72b4a624e7f08cd7a7f4e7edf5a8782536bdf04a41c answers_sha256=0880a648a354599bf392727d4f9f4ba157653453f470d8727e19df0754f36473 unknown_commands=0
2026-12-02 12:36:51 UTC  DONE  all conditions hold
2026-12-02 12:55:46 UTC  DONE  all conditions hold
```
