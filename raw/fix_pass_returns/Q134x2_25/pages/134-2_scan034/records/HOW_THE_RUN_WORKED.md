# How the run worked: Q134x2_25_134-2_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_25_134-2_034

Page: cote 134-2, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:17:03 UTC  PLACES  places=8 pictures=8 his=0 placed_by_map=44
2026-12-02 13:17:58 UTC  CROP  P01 P01_c01.jpg scan_box=766,19,922,144 size=700x561 on=page.jpg
2026-12-02 13:17:59 UTC  CROP  P02 P02_c01.jpg scan_box=168,126,284,197 size=700x428
2026-12-02 13:17:59 UTC  CROP  P04 P04_c01.jpg scan_box=1454,256,1550,320 size=700x467
2026-12-02 13:17:59 UTC  CROP  P04 P04_c02.jpg scan_box=1546,256,1668,331 size=700x430
2026-12-02 13:17:59 UTC  CROP  P10 P10_c01.jpg scan_box=910,541,1109,619 size=700x274
2026-12-02 13:17:59 UTC  CROP  P21 P21_c01.jpg scan_box=419,803,533,877 size=700x454
2026-12-02 13:17:59 UTC  CROP  P24 P24_c01.jpg scan_box=1406,790,1582,875 size=700x338
2026-12-02 13:18:00 UTC  CROP  P44 P44_c01.jpg scan_box=1008,2165,1122,2227 size=700x381
2026-12-02 13:18:00 UTC  CROP  P45 P45_c01.jpg scan_box=7,15,144,128 size=700x577 on=page.jpg
2026-12-02 13:19:19 UTC  CROP  P01 P01_c02.jpg scan_box=11,23,124,116 size=700x576 on=page.jpg
2026-12-02 13:19:20 UTC  CROP  P45 P45_c02.jpg scan_box=782,27,914,128 size=700x536 on=page.jpg
2026-12-02 13:19:46 UTC  READINGS  places=8 letters=8 seen_sha256=239c9c389d91c4b6787537e9ba3963d44896264a7db31d43de0fc05f394ff974
2026-12-02 13:25:34 UTC  APPLY  places=8 changed=5 page_sha256=f6b70547854ebf4dc3c2dedbdd14363df566f279efe995c0dd938b6364b48462 answers_sha256=4d50962fd024446602f9c4d1bd76d1e3958cb012f13b8907ce67297e0c02e3b4 unknown_commands=0
2026-12-02 13:25:34 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
```
