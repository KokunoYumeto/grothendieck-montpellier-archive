# How the run worked: Q57_20_57_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_20_57_103

Page: cote 57, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 14:42:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:30:22 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=4
2026-12-03 14:30:49 UTC  CROP  P01 P01_c01.jpg scan_box=720,56,817,129 size=700x527
2026-12-03 14:30:49 UTC  CROP  P01 P01_c02.jpg scan_box=810,60,1033,123 size=700x198
2026-12-03 14:30:49 UTC  CROP  P02 P02_c01.jpg scan_box=1294,68,1435,140 size=700x357
2026-12-03 14:30:49 UTC  CROP  P03 P03_c01.jpg scan_box=614,153,679,195 size=700x452
2026-12-03 14:30:49 UTC  CROP  P04 P04_c01.jpg scan_box=956,134,1289,205 size=700x149
2026-12-03 14:31:18 UTC  READINGS  places=4 letters=8 seen_sha256=75adc21abf48e38db00665f6ea80a3c5506323952efd77c20bbf418b59ad3154
2026-12-03 14:31:49 UTC  APPLY  places=4 changed=3 page_sha256=54e050df5e8d581fa4373f1365d46cbacdf710d4b6624dcfb4bc9d8462e53164 answers_sha256=e0657ebce923d39fdc1f50f5b5245b9aab132e9e69f89b23337b1d5e0678cd6c unknown_commands=0
2026-12-03 14:31:49 UTC  DONE  all conditions hold
2026-12-03 14:42:54 UTC  DONE  all conditions hold
```
