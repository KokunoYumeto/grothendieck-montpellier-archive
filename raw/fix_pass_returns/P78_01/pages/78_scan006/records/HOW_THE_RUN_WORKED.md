# How the run worked: P78_01_78_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_01_78_006

Page: cote 78, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 10 |

Changed without a close-up: X01 (none (G05 x0.85)), X02 (none (G05 x0.85)).

## The log

```
2026-12-02 08:30:28 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=21
2026-12-02 08:32:15 UTC  CROP  P01 P01_c01.jpg scan_box=750,51,1064,154 size=700x230
2026-12-02 08:32:15 UTC  CROP  P02 P02_c01.jpg scan_box=726,153,860,239 size=700x449
2026-12-02 08:32:16 UTC  CROP  P03 P03_c01.jpg scan_box=1065,157,1198,238 size=700x426
2026-12-02 08:32:16 UTC  CROP  P04 P04_c01.jpg scan_box=1418,186,1528,242 size=700x356
2026-12-02 08:32:16 UTC  CROP  P05 P05_c01.jpg scan_box=651,366,903,454 size=700x244
2026-12-02 08:32:17 UTC  CROP  P06 P06_c01.jpg scan_box=1103,358,1591,441 size=700x119
2026-12-02 08:32:17 UTC  CROP  P07 P07_c01.jpg scan_box=1159,418,1594,554 size=700x219
2026-12-02 08:32:17 UTC  CROP  P08 P08_c01.jpg scan_box=559,581,652,670 size=700x670
2026-12-02 08:32:18 UTC  CROP  P10 P10_c01.jpg scan_box=272,931,354,1014 size=692x700
2026-12-02 08:32:18 UTC  CROP  P11 P11_c01.jpg scan_box=305,1020,459,1108 size=700x400
2026-12-02 08:32:19 UTC  CROP  P12 P12_c01.jpg scan_box=1465,998,1622,1080 size=700x366
2026-12-02 08:32:19 UTC  CROP  P13 P13_c01.jpg scan_box=275,1118,435,1209 size=700x398
2026-12-02 08:34:07 UTC  CROP  P14 P14_c01.jpg scan_box=279,1347,444,1437 size=700x382
2026-12-02 08:34:07 UTC  CROP  P15 P15_c01.jpg scan_box=853,1285,1240,1444 size=700x288
2026-12-02 08:34:07 UTC  CROP  P16 P16_c01.jpg scan_box=307,1895,954,2037 size=700x154
2026-12-02 08:34:08 UTC  CROP  P17 P17_c01.jpg scan_box=593,1952,1262,2050 size=700x103
2026-12-02 08:34:08 UTC  CROP  P18 P18_c01.jpg scan_box=315,2033,1006,2130 size=700x98
2026-12-02 08:34:09 UTC  CROP  P19 P19_c01.jpg scan_box=745,2100,1042,2203 size=700x243
2026-12-02 08:34:09 UTC  CROP  P20 P20_c01.jpg scan_box=521,2196,581,2265 size=609x700
2026-12-02 08:34:09 UTC  CROP  P21 P21_c01.jpg scan_box=720,2184,862,2253 size=700x340
2026-12-02 08:34:10 UTC  CROP  P20 P20_c02.jpg scan_box=864,2175,941,2248 size=700x664
2026-12-02 08:34:10 UTC  CROP  P06 P06_c02.jpg scan_box=1311,366,1584,434 size=700x174
2026-12-02 08:35:55 UTC  READINGS  places=20 letters=40 seen_sha256=7bbeff05e9b03215937e8ad6a7b94dc40317ae28bcf0a832b658869fe7d5ee80
2026-12-02 08:43:21 UTC  APPLY  places=20 changed=12 page_sha256=f7ce52e6fab280cd0055ca0458e119cd8586f11c6eabd170b70c7877f1421e02 answers_sha256=3b792d9ca5b49d216924ff59eca5c2a1e013236cbeb589df7fdf6d3ef6656cf6 unknown_commands=0
2026-12-02 08:43:21 UTC  DONE  all conditions hold
2026-12-02 08:47:31 UTC  APPLY  places=20 changed=12 page_sha256=f7ce52e6fab280cd0055ca0458e119cd8586f11c6eabd170b70c7877f1421e02 answers_sha256=bd08f7e742844921cc7c12586d29117eb55938186de75d36aa628828b5ef22c4 unknown_commands=0
2026-12-02 08:47:31 UTC  DONE  all conditions hold
2026-12-02 08:48:07 UTC  DONE  all conditions hold
```
