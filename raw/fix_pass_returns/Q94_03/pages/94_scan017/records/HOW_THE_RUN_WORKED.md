# How the run worked: Q94_03_94_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_03_94_017

Page: cote 94, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:13:09 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=27
2026-12-02 12:14:15 UTC  CROP  P01 P01_c01.jpg scan_box=675,72,885,158 size=700x287
2026-12-02 12:14:15 UTC  CROP  P01 P01_c02.jpg scan_box=1256,66,1474,163 size=700x311
2026-12-02 12:14:16 UTC  CROP  P02 P02_c01.jpg scan_box=280,366,610,449 size=700x176
2026-12-02 12:14:16 UTC  CROP  P04 P04_c01.jpg scan_box=1404,427,1533,485 size=700x315
2026-12-02 12:14:16 UTC  CROP  P05 P05_c01.jpg scan_box=334,533,653,608 size=700x165
2026-12-02 12:14:16 UTC  CROP  P06 P06_c01.jpg scan_box=1472,498,1665,577 size=700x287
2026-12-02 12:14:17 UTC  CROP  P08 P08_c01.jpg scan_box=930,671,1042,736 size=700x406
2026-12-02 12:14:17 UTC  CROP  P10 P10_c01.jpg scan_box=1106,914,1533,1095 size=700x297
2026-12-02 12:14:17 UTC  CROP  P11 P11_c01.jpg scan_box=365,1090,477,1168 size=700x488
2026-12-02 12:14:17 UTC  CROP  P12 P12_c01.jpg scan_box=709,1069,772,1147 size=565x700
2026-12-02 12:14:18 UTC  CROP  P14 P14_c01.jpg scan_box=1136,1201,1528,1294 size=700x166
2026-12-02 12:14:18 UTC  CROP  P15 P15_c01.jpg scan_box=851,1289,1022,1390 size=700x413
2026-12-02 12:14:18 UTC  CROP  P16 P16_c01.jpg scan_box=749,1382,871,1465 size=700x476
2026-12-02 12:14:19 UTC  CROP  P17 P17_c01.jpg scan_box=855,1410,969,1479 size=700x424
2026-12-02 12:14:19 UTC  CROP  P22 P22_c01.jpg scan_box=330,1918,609,2005 size=700x218
2026-12-02 12:14:19 UTC  CROP  P25 P25_c01.jpg scan_box=874,2076,958,2125 size=700x408
2026-12-02 12:14:19 UTC  CROP  P26 P26_c01.jpg scan_box=1131,2069,1397,2121 size=700x137
2026-12-02 12:14:19 UTC  CROP  P27 P27_c01.jpg scan_box=1408,2068,1644,2119 size=700x151
2026-12-02 12:15:17 UTC  READINGS  places=17 letters=31 seen_sha256=c02c4918296b6e19b9a290058e59e2d3dac7fc243142cc089e7bd38d88dab9c4
2026-12-02 12:16:36 UTC  CROP  P01 P01_c03.jpg scan_box=677,78,737,142 size=656x700
2026-12-02 12:16:36 UTC  CROP  P10 P10_c02.jpg scan_box=1455,827,1555,881 size=700x378
2026-12-02 12:17:57 UTC  APPLY  places=17 changed=9 page_sha256=47a319c3626609ccaa327aa782567289109ccf311fbde9f5d9559205ea2478c3 answers_sha256=fcba2389622196e104e358a8e52806acc4af7db99dc84f6d3894bfc291706201 unknown_commands=0
2026-12-02 12:17:57 UTC  DONE  all conditions hold
2026-12-02 12:45:59 UTC  DONE  all conditions hold
```
