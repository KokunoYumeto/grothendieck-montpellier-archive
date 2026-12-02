# How the run worked: Q23_09_23_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_09_23_067

Page: cote 23, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:40 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=11
2026-12-02 13:07:56 UTC  CROP  P01 P01_c01.jpg scan_box=397,498,510,578 size=700x496
2026-12-02 13:07:56 UTC  CROP  P03 P03_c01.jpg scan_box=743,659,838,713 size=700x398
2026-12-02 13:07:56 UTC  CROP  P04 P04_c01.jpg scan_box=292,727,451,814 size=700x383
2026-12-02 13:07:56 UTC  CROP  P05 P05_c01.jpg scan_box=361,810,517,869 size=700x265
2026-12-02 13:07:57 UTC  CROP  P07 P07_c01.jpg scan_box=207,914,367,1007 size=700x407
2026-12-02 13:07:57 UTC  CROP  P09 P09_c01.jpg scan_box=718,1274,931,1366 size=700x302
2026-12-02 13:07:57 UTC  CROP  P10 P10_c01.jpg scan_box=753,1369,1066,1436 size=700x150
2026-12-02 13:09:01 UTC  READINGS  places=7 letters=11 seen_sha256=c38d9f7069391d73b18bb83767e7bb423234487e4a4ed5d2f7baa0f35ed1e774
2026-12-02 13:11:17 UTC  APPLY  places=7 changed=4 page_sha256=eaed13a1629733c284235b87d2d4f9e5fcf6d1d838d1f384560e646d6c2618d1 answers_sha256=1583eb976b7e5bee85fcfbc9322d5bec62b42e91aec3b69ebda556eb022beeeb unknown_commands=0
2026-12-02 13:11:17 UTC  DONE  all conditions hold
2026-12-02 13:44:43 UTC  DONE  all conditions hold
```
