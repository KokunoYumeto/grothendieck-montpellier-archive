# How the run worked: Q157x3_51_157-3_254

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_51_157-3_254

Page: cote 157-3, scan 254. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:07 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=14
2026-12-03 15:27:36 UTC  CROP  P02 P02_c01.jpg scan_box=638,303,834,384 size=700x289
2026-12-03 15:27:36 UTC  CROP  P04 P04_c01.jpg scan_box=231,527,360,614 size=700x472
2026-12-03 15:27:36 UTC  CROP  P05 P05_c01.jpg scan_box=1368,755,1473,838 size=700x553
2026-12-03 15:27:37 UTC  CROP  P06 P06_c01.jpg scan_box=891,905,1072,986 size=700x313
2026-12-03 15:27:37 UTC  CROP  P07 P07_c01.jpg scan_box=878,1123,1073,1236 size=700x406
2026-12-03 15:27:37 UTC  CROP  P08 P08_c01.jpg scan_box=252,1373,375,1442 size=700x393
2026-12-03 15:27:37 UTC  CROP  P10 P10_c01.jpg scan_box=510,1587,661,1657 size=700x325
2026-12-03 15:27:38 UTC  CROP  P11 P11_c01.jpg scan_box=1103,1500,1485,1610 size=700x202
2026-12-03 15:27:38 UTC  CROP  P12 P12_c01.jpg scan_box=905,1669,1119,1820 size=700x494
2026-12-03 15:27:38 UTC  CROP  P13 P13_c01.jpg scan_box=996,1792,1142,1896 size=700x499
2026-12-03 15:27:38 UTC  CROP  P13 P13_c02.jpg scan_box=1455,1930,1662,2027 size=700x328 on=G06
2026-12-03 15:27:38 UTC  CROP  P13 P13_c03.jpg scan_box=1422,1873,1571,1950 size=700x362
2026-12-03 15:27:39 UTC  CROP  P14 P14_c01.jpg scan_box=742,2168,922,2301 size=700x517
2026-12-03 15:27:40 UTC  CROP  P14 P14_c02.jpg scan_box=1224,2140,1372,2252 size=700x530
2026-12-03 15:28:51 UTC  CROP  P13 P13_c04.jpg scan_box=246,1889,331,1991 size=583x700
2026-12-03 15:28:51 UTC  CROP  P14 P14_c03.jpg scan_box=248,2257,370,2325 size=700x390
2026-12-03 15:29:31 UTC  READINGS  places=11 letters=11 seen_sha256=2e6e6573623b36257f3c960a75cbd62a12ff5403e3047749c968772c1e0c81c9
2026-12-03 15:33:11 UTC  APPLY  places=11 changed=9 page_sha256=9543e47613f28baf6c52e2cce14096744187529c7395baedf87a6b6ff3e9dc68 answers_sha256=56c7a3732aa49e221c9da73f03fa9a6da4bca05ee7f29eac2e05511e4648d4ae unknown_commands=0
2026-12-03 15:33:11 UTC  DONE  all conditions hold
```
