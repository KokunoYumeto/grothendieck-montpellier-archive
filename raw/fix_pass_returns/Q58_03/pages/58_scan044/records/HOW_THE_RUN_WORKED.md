# How the run worked: Q58_03_58_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_03_58_044

Page: cote 58, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:04 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-02 11:53:41 UTC  CROP  P01 P01_c01.jpg scan_box=253,88,496,184 size=700x277
2026-12-02 11:53:41 UTC  CROP  P03 P03_c01.jpg scan_box=1550,473,1659,535 size=700x398
2026-12-02 11:53:42 UTC  CROP  P04 P04_c01.jpg scan_box=426,533,780,633 size=700x198
2026-12-02 11:53:42 UTC  CROP  P05 P05_c01.jpg scan_box=320,627,816,785 size=700x223
2026-12-02 11:53:42 UTC  CROP  P06 P06_c01.jpg scan_box=791,683,1256,766 size=700x125
2026-12-02 11:53:42 UTC  CROP  P06 P06_c02.jpg scan_box=1264,680,1556,767 size=700x209
2026-12-02 11:53:42 UTC  CROP  P07 P07_c01.jpg scan_box=636,885,869,950 size=700x195
2026-12-02 11:54:36 UTC  READINGS  places=6 letters=11 seen_sha256=0ba2dd99d22cd2f1d1c9f1561494a211576ce4f7f35147395585cae57931899a
2026-12-02 11:55:19 UTC  CROP  X01 X01_c01.jpg scan_box=665,456,1022,557 size=700x198 on=G02
2026-12-02 11:56:08 UTC  APPLY  places=6 changed=5 page_sha256=facedafbe2d1153382d881d7aaec892fe995b583d68d2cd746c45f883a6c9afd answers_sha256=b5bd068f9bf314e25d988d84c439cb178ca6ab35c37f5e8a6d7c5b25d7635d92 unknown_commands=0
2026-12-02 11:56:08 UTC  DONE  all conditions hold
2026-12-02 12:14:44 UTC  DONE  all conditions hold
```
