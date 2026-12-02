# How the run worked: Q91_12_91_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_12_91_084

Page: cote 91, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:04 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=2
2026-12-02 13:01:11 UTC  CROP  P01 P01_c01.jpg scan_box=165,288,241,353 size=700x599 on=page.jpg
2026-12-02 13:01:11 UTC  CROP  P02 P02_c01.jpg scan_box=300,285,385,362 size=700x634 on=page.jpg
2026-12-02 13:01:12 UTC  CROP  P03 P03_c01.jpg scan_box=244,375,370,437 size=700x344 on=page.jpg
2026-12-02 13:01:12 UTC  CROP  P04 P04_c01.jpg scan_box=398,173,578,266 size=700x362 on=page.jpg
2026-12-02 13:01:12 UTC  CROP  P05 P05_c01.jpg scan_box=555,285,660,378 size=700x620 on=page.jpg
2026-12-02 13:01:12 UTC  CROP  P06 P06_c01.jpg scan_box=648,75,873,202 size=700x395 on=page.jpg
2026-12-02 13:01:13 UTC  CROP  P07 P07_c01.jpg scan_box=479,540,603,628 size=700x497 on=page.jpg
2026-12-02 13:01:13 UTC  CROP  P07 P07_c02.jpg scan_box=477,966,617,1054 size=700x440 on=page.jpg
2026-12-02 13:01:13 UTC  CROP  P09 P09_c01.jpg scan_box=154,540,278,779 size=363x700 on=page.jpg
2026-12-02 13:01:13 UTC  CROP  P10 P10_c01.jpg scan_box=1549,179,1684,434 size=371x700
2026-12-02 13:01:14 UTC  CROP  P11 P11_c01.jpg scan_box=1582,406,1684,622 size=331x700
2026-12-02 13:02:18 UTC  CROP  P04 P04_c02.jpg scan_box=151,341,205,406 size=582x700 on=page.jpg
2026-12-02 13:02:18 UTC  READINGS  places=10 letters=18 seen_sha256=e5118b5f176620e724e45b19546ba74d9760b3700f49062df062b922d18da822
2026-12-02 13:02:50 UTC  CROP  P09 P09_c02.jpg scan_box=817,482,1421,568 size=700x100 on=G01
2026-12-02 13:05:01 UTC  CROP  X01 X01_c01.jpg scan_box=1111,961,1650,1062 size=700x131 on=page.jpg
2026-12-02 13:06:37 UTC  APPLY  places=10 changed=4 page_sha256=b1716f49b363fa4283027586a23d895810857faad1b0bfa115401eadaabe8166 answers_sha256=dc0e03a65d99c3a1e6da544e6f01c7dddc4f31497eced80f1878efb6e4ae3b2d unknown_commands=0
2026-12-02 13:06:37 UTC  DONE  all conditions hold
2026-12-02 13:09:59 UTC  APPLY  places=10 changed=4 page_sha256=b1716f49b363fa4283027586a23d895810857faad1b0bfa115401eadaabe8166 answers_sha256=a6b658f2279a481db857939dce28ab88e7456c3c87051cdbd1207356b4c30c76 unknown_commands=0
2026-12-02 13:09:59 UTC  DONE  all conditions hold
2026-12-02 13:13:05 UTC  DONE  all conditions hold
```
