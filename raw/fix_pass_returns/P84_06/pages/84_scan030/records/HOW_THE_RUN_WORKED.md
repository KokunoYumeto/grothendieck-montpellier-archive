# How the run worked: P84_06_84_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_06_84_030

Page: cote 84, scan 30. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:37:16 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=24
2026-12-01 18:38:07 UTC  CROP  P01 P01_c01.jpg scan_box=631,132,827,209 size=700x275
2026-12-01 18:38:08 UTC  CROP  P01 P01_c02.jpg scan_box=1009,108,1280,192 size=700x217
2026-12-01 18:38:10 UTC  CROP  P02 P02_c01.jpg scan_box=783,315,900,389 size=700x443
2026-12-01 18:38:11 UTC  CROP  P03 P03_c01.jpg scan_box=837,407,900,471 size=689x700
2026-12-01 18:38:12 UTC  CROP  P04 P04_c01.jpg scan_box=533,541,679,607 size=700x316
2026-12-01 18:38:13 UTC  CROP  P13 P13_c01.jpg scan_box=202,1149,410,1285 size=700x458
2026-12-01 18:38:14 UTC  CROP  P14 P14_c01.jpg scan_box=617,1095,847,1183 size=700x268
2026-12-01 18:38:14 UTC  CROP  P15 P15_c01.jpg scan_box=608,1092,865,1237 size=700x395
2026-12-01 18:38:15 UTC  CROP  P18 P18_c01.jpg scan_box=593,1560,814,1649 size=700x282
2026-12-01 18:38:15 UTC  CROP  P21 P21_c01.jpg scan_box=589,1933,723,2027 size=700x491
2026-12-01 18:38:16 UTC  CROP  P22 P22_c01.jpg scan_box=852,1905,1287,2026 size=700x195
2026-12-01 18:38:17 UTC  CROP  P22 P22_c02.jpg scan_box=1078,1894,1183,1988 size=700x627
2026-12-01 18:38:18 UTC  CROP  P23 P23_c01.jpg scan_box=818,2109,934,2204 size=700x573
2026-12-01 18:38:18 UTC  CROP  P24 P24_c01.jpg scan_box=1233,2156,1328,2233 size=700x567
2026-12-01 18:38:19 UTC  CROP  P24 P24_c02.jpg scan_box=1575,2156,1660,2232 size=700x626
2026-12-01 18:38:20 UTC  CROP  P25 P25_c01.jpg scan_box=1419,1820,1667,2063 size=700x686 on=G04
2026-12-01 18:38:20 UTC  CROP  P26 P26_c01.jpg scan_box=604,2260,866,2343 size=700x222 on=G04
2026-12-01 18:39:33 UTC  READINGS  places=21 letters=41 seen_sha256=04733a43e003fd7a8f1da3811a2160ceb95f6b12571c318ca83d67565aeb8506
2026-12-01 18:40:42 UTC  CROP  P25 P25_c02.jpg scan_box=86,1989,184,2318 size=209x700 on=G04
2026-12-01 18:42:36 UTC  APPLY-STOPPED  row P26: confidence is ''; write high, medium or low.
2026-12-01 18:42:46 UTC  APPLY  places=21 changed=4 page_sha256=bc35d1c844837749d33cb9e084db403dcd7ed8c7a1874a7010e067f76c942040 answers_sha256=24246afae9140a9d877ad2b28213ff05f232ecc2d814fce0de6aa166ebc49d10 unknown_commands=0
2026-12-01 18:42:46 UTC  DONE  all conditions hold
```
