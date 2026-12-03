# How the run worked: Q157x5_66_157-5_330

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_66_157-5_330

Page: cote 157-5, scan 330. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:59 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=13
2026-12-03 15:43:09 UTC  CROP  P01 P01_c01.jpg scan_box=221,129,506,250 size=700x297
2026-12-03 15:43:10 UTC  CROP  P02 P02_c01.jpg scan_box=781,234,984,335 size=700x348
2026-12-03 15:43:10 UTC  CROP  P03 P03_c01.jpg scan_box=640,432,819,520 size=700x344
2026-12-03 15:43:10 UTC  CROP  P04 P04_c01.jpg scan_box=1311,615,1485,736 size=700x487
2026-12-03 15:43:10 UTC  CROP  P05 P05_c01.jpg scan_box=229,777,319,872 size=663x700
2026-12-03 15:43:11 UTC  CROP  P09 P09_c01.jpg scan_box=1175,1053,1361,1181 size=700x482
2026-12-03 15:43:11 UTC  CROP  P10 P10_c01.jpg scan_box=595,1596,738,1773 size=566x700
2026-12-03 15:43:11 UTC  CROP  P12 P12_c01.jpg scan_box=782,1848,1020,1973 size=700x368
2026-12-03 15:43:12 UTC  CROP  P13 P13_c01.jpg scan_box=527,2075,760,2179 size=700x312
2026-12-03 15:43:12 UTC  CROP  P13 P13_c02.jpg scan_box=786,2038,1030,2153 size=700x330
2026-12-03 15:43:12 UTC  CROP  P13 P13_c03.jpg scan_box=666,2194,851,2297 size=700x390
2026-12-03 15:43:12 UTC  CROP  P14 P14_c01.jpg scan_box=19,351,312,914 size=364x700
2026-12-03 15:43:13 UTC  CROP  P14 P14_c02.jpg scan_box=51,0,504,463 size=685x700
2026-12-03 15:44:01 UTC  CROP  P14 P14_c03.jpg scan_box=19,0,496,922 size=362x700
2026-12-03 15:45:03 UTC  READINGS  places=10 letters=10 seen_sha256=23e936ec1369c751182978461ea3a8850c2623b5a918174fa12b1e9eaa62bb9d
2026-12-03 15:48:18 UTC  APPLY  places=10 changed=7 page_sha256=3f6ba4bfbf5ff77b1e804058b6c76c57e826b084f07c31589ebfaa1d0d4c3e8c answers_sha256=8cc5d915bc43133c58fddcf25b1720e3af102cb36c31ef028663f4439f130752 unknown_commands=0
2026-12-03 15:48:18 UTC  DONE  all conditions hold
```
