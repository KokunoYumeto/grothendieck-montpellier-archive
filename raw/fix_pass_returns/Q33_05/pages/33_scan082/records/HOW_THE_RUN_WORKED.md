# How the run worked: Q33_05_33_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_05_33_082

Page: cote 33, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:34 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=12
2026-12-02 12:57:39 UTC  CROP  P01 P01_c01.jpg scan_box=639,103,827,185 size=700x305
2026-12-02 12:57:39 UTC  CROP  P02 P02_c01.jpg scan_box=254,203,465,310 size=700x355
2026-12-02 12:57:39 UTC  CROP  P03 P03_c01.jpg scan_box=635,375,883,488 size=700x319
2026-12-02 12:57:40 UTC  CROP  P03 P03_c02.jpg scan_box=1351,354,1596,462 size=700x309
2026-12-02 12:57:40 UTC  CROP  P04 P04_c01.jpg scan_box=497,581,709,717 size=700x449
2026-12-02 12:57:40 UTC  CROP  P04 P04_c02.jpg scan_box=963,585,1173,685 size=700x333
2026-12-02 12:57:40 UTC  CROP  P05 P05_c01.jpg scan_box=930,712,1177,819 size=700x303
2026-12-02 12:57:41 UTC  CROP  P06 P06_c01.jpg scan_box=448,863,657,986 size=700x412
2026-12-02 12:57:41 UTC  CROP  P06 P06_c02.jpg scan_box=886,861,1142,999 size=700x377
2026-12-02 12:57:41 UTC  CROP  P08 P08_c01.jpg scan_box=251,1264,452,1381 size=700x407
2026-12-02 12:57:41 UTC  CROP  P09 P09_c01.jpg scan_box=946,1241,1065,1332 size=700x535
2026-12-02 12:57:42 UTC  CROP  P10 P10_c01.jpg scan_box=1170,1223,1498,1316 size=700x198
2026-12-02 12:57:42 UTC  CROP  P11 P11_c01.jpg scan_box=588,1355,708,1491 size=618x700
2026-12-02 12:57:42 UTC  CROP  P12 P12_c01.jpg scan_box=588,1466,1002,1612 size=700x247
2026-12-02 12:59:24 UTC  READINGS  places=12 letters=23 seen_sha256=269f37b983ac178359caf7c9e103348a9257f62cdb1dbbc3656de73319e95b80
2026-12-02 13:01:16 UTC  CROP  P06 P06_c03.jpg scan_box=1122,879,1227,945 size=700x440
2026-12-02 13:02:58 UTC  APPLY  places=12 changed=8 page_sha256=b5b0d89d4ee89d3598056bbded2fdf96db8a982b0457c380712c0c6319f97a92 answers_sha256=c5c853e97878695307b11d4fa0aed0366a1d8787ff429ae9b247b566091e27c8 unknown_commands=0
2026-12-02 13:02:58 UTC  DONE  all conditions hold
2026-12-02 13:05:29 UTC  DONE  all conditions hold
```
