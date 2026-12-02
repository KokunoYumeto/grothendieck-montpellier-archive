# How the run worked: Q64_09_64_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_09_64_114

Page: cote 64, scan 114. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:05 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=12
2026-12-02 12:39:06 UTC  CROP  P02 P02_c01.jpg scan_box=277,302,451,384 size=700x330
2026-12-02 12:39:07 UTC  CROP  P03 P03_c01.jpg scan_box=461,395,561,499 size=673x700
2026-12-02 12:39:07 UTC  CROP  P06 P06_c01.jpg scan_box=647,1007,1207,1140 size=700x166
2026-12-02 12:39:07 UTC  CROP  P07 P07_c01.jpg scan_box=580,1284,851,1390 size=700x274
2026-12-02 12:39:07 UTC  CROP  P07 P07_c02.jpg scan_box=924,1251,1151,1344 size=700x287
2026-12-02 12:39:08 UTC  CROP  P08 P08_c01.jpg scan_box=244,1437,366,1506 size=700x396
2026-12-02 12:39:08 UTC  CROP  P09 P09_c01.jpg scan_box=1204,1578,1366,1703 size=700x540
2026-12-02 12:39:08 UTC  CROP  P10 P10_c01.jpg scan_box=598,1730,815,1902 size=700x555
2026-12-02 12:39:08 UTC  CROP  P12 P12_c01.jpg scan_box=631,2123,918,2266 size=700x349
2026-12-02 12:39:08 UTC  CROP  P12 P12_c02.jpg scan_box=702,2256,966,2342 size=700x228
2026-12-02 12:39:09 UTC  CROP  P13 P13_c01.jpg scan_box=20,1236,347,1513 size=700x593 on=G03
2026-12-02 12:39:09 UTC  CROP  P13 P13_c02.jpg scan_box=16,1343,366,1727 size=638x700 on=G03
2026-12-02 12:41:05 UTC  CROP  P12 P12_c03.jpg scan_box=748,2187,938,2284 size=700x357
2026-12-02 12:41:48 UTC  READINGS  places=9 letters=16 seen_sha256=07f8699bb3b72527297c797edf09f944f513c994bb516e7772c07f3c44d57aab
2026-12-02 12:43:29 UTC  APPLY  places=9 changed=7 page_sha256=42d156edd38c049ebf096e7d15092305081b34e34187ae51fa3b0c441648b984 answers_sha256=c0a0e484e7972613d2029ae75cc12af1a50178f492fb4729b008e5c4120e4311 unknown_commands=0
2026-12-02 12:43:30 UTC  DONE  all conditions hold
2026-12-02 13:15:35 UTC  DONE  all conditions hold
```
