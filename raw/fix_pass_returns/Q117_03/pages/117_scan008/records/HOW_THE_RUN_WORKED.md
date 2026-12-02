# How the run worked: Q117_03_117_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_03_117_008

Page: cote 117, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 19:34:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:40 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-02 19:30:36 UTC  CROP  P01 P01_c01.jpg scan_box=753,485,896,598 size=700x553
2026-12-02 19:30:36 UTC  CROP  P05 P05_c01.jpg scan_box=347,669,682,771 size=700x213
2026-12-02 19:30:37 UTC  CROP  P06 P06_c01.jpg scan_box=1099,1166,1420,1348 size=700x397
2026-12-02 19:30:38 UTC  CROP  P06 P06_c02.jpg scan_box=946,2109,1398,2315 size=700x319
2026-12-02 19:30:38 UTC  CROP  P08 P08_c01.jpg scan_box=196,1338,385,1495 size=700x581 on=G02
2026-12-02 19:30:39 UTC  CROP  P09 P09_c01.jpg scan_box=202,1896,377,2029 size=700x532 on=G02
2026-12-02 19:30:39 UTC  CROP  P02 P02_c01.jpg scan_box=196,535,426,676 size=700x429
2026-12-02 19:30:40 UTC  CROP  P06 P06_c03.jpg scan_box=523,711,1469,887 size=700x130
2026-12-02 19:31:23 UTC  READINGS  places=6 letters=11 seen_sha256=76c127873394da15695b9082b2f176665747eb1788069d1a07ff928a99257fe1
2026-12-02 19:31:43 UTC  CROP  P09 P09_c02.jpg scan_box=1243,1150,1380,1241 size=700x465 on=G02
2026-12-02 19:33:56 UTC  APPLY-STOPPED  rows P06 and P08 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:34:19 UTC  APPLY  places=6 changed=3 page_sha256=352d32e1f1551c96e14d723428640349f8f8f5825a4e39ef35ed68337f3bb53f answers_sha256=bd06fc1e588432ca15195cd469e24ec1a65cd3b1131c872aa0e095f5396b8d55 unknown_commands=0
2026-12-02 19:34:20 UTC  DONE  all conditions hold
```
