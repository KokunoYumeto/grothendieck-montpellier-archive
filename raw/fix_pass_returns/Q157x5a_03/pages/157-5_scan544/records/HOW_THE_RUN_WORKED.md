# How the run worked: Q157x5a_03_157-5_544

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_03_157-5_544

Page: cote 157-5, scan 544. Written by tools/done.py from out/progress.log, 2026-12-03 17:51:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:46:04 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=28
2026-12-03 17:47:03 UTC  CROP  P01 P01_c01.jpg scan_box=215,90,389,172 size=700x330
2026-12-03 17:47:04 UTC  CROP  P05 P05_c01.jpg scan_box=230,377,318,460 size=700x660
2026-12-03 17:47:05 UTC  CROP  P06 P06_c01.jpg scan_box=515,364,633,454 size=700x534
2026-12-03 17:47:06 UTC  CROP  P15 P15_c01.jpg scan_box=597,1065,912,1179 size=700x253
2026-12-03 17:47:07 UTC  CROP  P18 P18_c01.jpg scan_box=540,1359,785,1523 size=700x469
2026-12-03 17:47:08 UTC  CROP  P18 P18_c02.jpg scan_box=1246,1296,1539,1398 size=700x244
2026-12-03 17:47:09 UTC  CROP  P21 P21_c01.jpg scan_box=1131,1729,1246,1811 size=700x499
2026-12-03 17:47:09 UTC  CROP  P24 P24_c01.jpg scan_box=361,2069,567,2174 size=700x357
2026-12-03 17:47:10 UTC  CROP  P24 P24_c02.jpg scan_box=564,2029,1038,2118 size=700x131
2026-12-03 17:47:11 UTC  CROP  P26 P26_c01.jpg scan_box=248,2240,417,2339 size=700x410
2026-12-03 17:47:12 UTC  CROP  P28 P28_c01.jpg scan_box=710,2251,969,2342 size=700x246
2026-12-03 17:47:12 UTC  CROP  P28 P28_c02.jpg scan_box=1040,2249,1318,2348 size=700x249
2026-12-03 17:48:21 UTC  READINGS  places=9 letters=9 seen_sha256=75202b0defc9d7d32fb645e509f37d0e3e34e151b491c6bd16a5369a422b7a2b
2026-12-03 17:50:57 UTC  APPLY  places=9 changed=7 page_sha256=210e942148e8c6a5d03edb30066d7b0e4fb0277f1c2b005bb9c933dc3add5f0f answers_sha256=7cf1968f7392c6094797d5dc99e5f9facb7d38d1765dc2ddb70befa8eb138736 unknown_commands=0
2026-12-03 17:50:57 UTC  DONE  all conditions hold
2026-12-03 17:51:37 UTC  DONE  all conditions hold
```
