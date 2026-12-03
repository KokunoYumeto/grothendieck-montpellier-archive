# How the run worked: Q157x1_29_157-1_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_29_157-1_147

Page: cote 157-1, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 16:26:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:20:37 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=25
2026-12-03 16:21:20 UTC  CROP  P04 P04_c01.jpg scan_box=1320,119,1552,212 size=700x281
2026-12-03 16:21:20 UTC  CROP  P09 P09_c01.jpg scan_box=257,670,523,761 size=700x239
2026-12-03 16:21:20 UTC  CROP  P10 P10_c01.jpg scan_box=966,761,1332,899 size=700x264
2026-12-03 16:21:20 UTC  CROP  P11 P11_c01.jpg scan_box=938,935,1645,1045 size=700x109
2026-12-03 16:21:21 UTC  CROP  P12 P12_c01.jpg scan_box=650,1197,981,1304 size=700x226
2026-12-03 16:21:21 UTC  CROP  P13 P13_c01.jpg scan_box=807,1379,1449,1492 size=700x123
2026-12-03 16:21:21 UTC  CROP  P18 P18_c01.jpg scan_box=488,1809,797,1948 size=700x315
2026-12-03 16:21:21 UTC  CROP  P22 P22_c01.jpg scan_box=926,1879,1350,2000 size=700x200
2026-12-03 16:21:21 UTC  CROP  P26 P26_c01.jpg scan_box=17,1960,391,2335 size=698x700 on=G04
2026-12-03 16:22:02 UTC  CROP  P22 P22_c02.jpg scan_box=973,1979,1277,2066 size=700x200
2026-12-03 16:22:02 UTC  CROP  P10 P10_c02.jpg scan_box=1102,771,1317,850 size=700x257
2026-12-03 16:22:02 UTC  CROP  P26 P26_c02.jpg scan_box=12,1885,376,2357 size=540x700 on=page.jpg
2026-12-03 16:22:38 UTC  CROP  P13 P13_c02.jpg scan_box=1286,1379,1454,1468 size=700x371
2026-12-03 16:23:11 UTC  READINGS  places=9 letters=9 seen_sha256=4c3e75fa184eda88d24997839cdb942ffe99212f5cdcabd6381cae3d7c490db5
2026-12-03 16:25:35 UTC  CROP  X01 X01_c01.jpg scan_box=1096,264,1455,378 size=700x222 on=G01
2026-12-03 16:26:48 UTC  APPLY  places=9 changed=10 page_sha256=cabf4f6f298eed7236bd0f4cbf78dd1657bb2f52c83e3db48c3a19751e8ecba4 answers_sha256=cfcfa8d36390dbe120edaef4f902caedd879682b5704175aad140b8c464bc975 unknown_commands=0
2026-12-03 16:26:48 UTC  DONE  all conditions hold
```
