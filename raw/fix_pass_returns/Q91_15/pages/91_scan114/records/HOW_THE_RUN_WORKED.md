# How the run worked: Q91_15_91_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_15_91_114

Page: cote 91, scan 114. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:36:31 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=7
2026-12-02 09:37:50 UTC  CROP  P01 P01_c01.jpg scan_box=243,68,373,164 size=700x517 on=page.jpg
2026-12-02 09:37:50 UTC  CROP  P02 P02_c01.jpg scan_box=912,199,1325,273 size=700x125
2026-12-02 09:37:50 UTC  CROP  P03 P03_c01.jpg scan_box=247,300,537,392 size=700x222 on=page.jpg
2026-12-02 09:37:50 UTC  CROP  P04 P04_c01.jpg scan_box=489,374,861,446 size=700x135
2026-12-02 09:37:50 UTC  CROP  P05 P05_c01.jpg scan_box=1019,375,1203,447 size=700x274
2026-12-02 09:37:51 UTC  CROP  P06 P06_c01.jpg scan_box=496,463,976,547 size=700x122
2026-12-02 09:37:51 UTC  CROP  P06 P06_c02.jpg scan_box=1192,482,1660,568 size=700x129
2026-12-02 09:37:51 UTC  CROP  P07 P07_c01.jpg scan_box=217,664,675,741 size=700x118
2026-12-02 09:37:51 UTC  CROP  P07 P07_c02.jpg scan_box=439,823,735,905 size=700x194
2026-12-02 09:37:51 UTC  CROP  P07 P07_c03.jpg scan_box=969,740,1298,996 size=700x545
2026-12-02 09:37:51 UTC  CROP  P07 P07_c04.jpg scan_box=1374,754,1667,829 size=700x179
2026-12-02 09:37:51 UTC  CROP  P07 P07_c05.jpg scan_box=574,1080,1153,1184 size=700x126 on=page.jpg
2026-12-02 09:38:48 UTC  READINGS  places=7 letters=14 seen_sha256=2d55bda685f66daa5952e374edcded3394249d41219d87b928630da5b12b0381
2026-12-02 09:42:45 UTC  APPLY  places=7 changed=4 page_sha256=d920c624000d8c6dd90adf74d9dbb700a5b381ab316e7cfb117d6a73edffb06c answers_sha256=f30f2b8323c8453cdffc1acb283d5522c32379a9d3af18ed87b73ea8b59f6b9a unknown_commands=0
2026-12-02 09:42:45 UTC  DONE  all conditions hold
2026-12-02 09:44:42 UTC  APPLY  places=7 changed=4 page_sha256=d920c624000d8c6dd90adf74d9dbb700a5b381ab316e7cfb117d6a73edffb06c answers_sha256=d574eb6b39a2633a38782a2454ee36546b40fac2844b9a2e5186cb659e5a2529 unknown_commands=0
2026-12-02 09:44:43 UTC  DONE  all conditions hold
2026-12-02 09:45:58 UTC  DONE  all conditions hold
```
