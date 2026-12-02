# How the run worked: Q19_02_19_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_02_19_008

Page: cote 19, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 10:21:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:36:42 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=16
2026-12-02 09:38:18 UTC  CROP  P01 P01_c01.jpg scan_box=510,31,862,144 size=700x225
2026-12-02 09:38:18 UTC  CROP  P02 P02_c01.jpg scan_box=799,173,976,249 size=700x301
2026-12-02 09:38:18 UTC  CROP  P04 P04_c01.jpg scan_box=586,458,814,536 size=700x239
2026-12-02 09:38:18 UTC  CROP  P05 P05_c01.jpg scan_box=1000,560,1113,617 size=700x353
2026-12-02 09:38:19 UTC  CROP  P06 P06_c01.jpg scan_box=829,641,1047,726 size=700x273
2026-12-02 09:38:19 UTC  CROP  P07 P07_c01.jpg scan_box=590,838,845,959 size=700x332
2026-12-02 09:38:19 UTC  CROP  P08 P08_c01.jpg scan_box=633,1024,860,1135 size=700x342
2026-12-02 09:38:19 UTC  CROP  P08 P08_c02.jpg scan_box=871,1018,1150,1135 size=700x294
2026-12-02 09:38:19 UTC  CROP  P09 P09_c01.jpg scan_box=700,1182,999,1301 size=700x279
2026-12-02 09:38:19 UTC  CROP  P12 P12_c01.jpg scan_box=777,1573,984,1693 size=700x406
2026-12-02 09:38:20 UTC  CROP  P13 P13_c01.jpg scan_box=962,1688,1224,1759 size=700x190
2026-12-02 09:38:20 UTC  CROP  P14 P14_c01.jpg scan_box=929,1761,1142,1871 size=700x362
2026-12-02 09:38:20 UTC  CROP  P15 P15_c01.jpg scan_box=984,1885,1199,2018 size=700x433
2026-12-02 09:38:20 UTC  CROP  P15 P15_c02.jpg scan_box=697,1910,791,1996 size=700x640
2026-12-02 09:38:21 UTC  CROP  P16 P16_c01.jpg scan_box=930,1993,1237,2092 size=700x226
2026-12-02 09:38:21 UTC  CROP  P16 P16_c02.jpg scan_box=700,2030,926,2118 size=700x273
2026-12-02 09:39:39 UTC  READINGS  places=14 letters=28 seen_sha256=2944648af094b03143c930c70973337760fc4817cf73be96210f111ea122f84b
2026-12-02 09:41:25 UTC  CROP  P07 P07_c02.jpg scan_box=965,844,1157,931 size=700x317
2026-12-02 09:41:25 UTC  CROP  P09 P09_c02.jpg scan_box=723,1170,804,1235 size=700x562
2026-12-02 09:41:25 UTC  CROP  P12 P12_c02.jpg scan_box=275,1639,383,1711 size=700x467
2026-12-02 09:43:06 UTC  APPLY  places=14 changed=6 page_sha256=bf659baf9e14f8f12b0d490626b8f1e982f4df562ce30386e6ffe9b73284fb1b answers_sha256=87645c363e67233f03251fabb3665cf4255ba1c8d9f67f71084178eb46e8e19f unknown_commands=0
2026-12-02 09:43:06 UTC  DONE  all conditions hold
2026-12-02 10:21:05 UTC  DONE  all conditions hold
```
