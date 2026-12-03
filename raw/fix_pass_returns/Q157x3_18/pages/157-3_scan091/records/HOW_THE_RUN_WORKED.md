# How the run worked: Q157x3_18_157-3_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_18_157-3_091

Page: cote 157-3, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:46 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=12
2026-12-03 17:14:33 UTC  CROP  P01 P01_c01.jpg scan_box=212,351,338,444 size=700x517
2026-12-03 17:14:34 UTC  CROP  P02 P02_c01.jpg scan_box=1018,425,1290,526 size=700x260
2026-12-03 17:14:34 UTC  CROP  P03 P03_c01.jpg scan_box=1429,415,1668,519 size=700x305
2026-12-03 17:14:35 UTC  CROP  P05 P05_c01.jpg scan_box=238,785,376,883 size=700x497
2026-12-03 17:14:35 UTC  CROP  P08 P08_c01.jpg scan_box=1063,1002,1174,1082 size=700x505
2026-12-03 17:14:36 UTC  CROP  P09 P09_c01.jpg scan_box=1230,1004,1373,1089 size=700x416
2026-12-03 17:14:36 UTC  CROP  P13 P13_c01.jpg scan_box=1140,1653,1646,1802 size=700x206 on=G03
2026-12-03 17:14:37 UTC  CROP  P13 P13_c02.jpg scan_box=1173,1756,1661,1921 size=700x237 on=G03
2026-12-03 17:14:37 UTC  CROP  P13 P13_c03.jpg scan_box=1209,1880,1667,2054 size=700x266 on=G03
2026-12-03 17:16:06 UTC  READINGS  places=7 letters=7 seen_sha256=06a1e6eb52801a6e124473513005410b2baa21c8c3dd6a665dcc494107fc99a9
2026-12-03 17:19:17 UTC  APPLY  places=7 changed=6 page_sha256=cd0ac883d95dd6632bf6822ae969e55641b1a4b44c8060af594e6face167aabd answers_sha256=3a568d4d53fc16935933a2a794a7ebed1a74bab0a26d02e24950d759231fc16b unknown_commands=0
2026-12-03 17:19:17 UTC  DONE  all conditions hold
2026-12-03 17:19:49 UTC  DONE  all conditions hold
2026-12-03 17:20:17 UTC  DONE  all conditions hold
```
