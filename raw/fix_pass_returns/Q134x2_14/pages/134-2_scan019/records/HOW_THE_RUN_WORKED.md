# How the run worked: Q134x2_14_134-2_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_14_134-2_019

Page: cote 134-2, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:16:26 UTC  PLACES  places=1 pictures=4 his=0 placed_by_map=5
2026-12-03 08:16:54 UTC  CROP  P08 P08_c01.jpg scan_box=115,826,276,954 size=700x557 on=page.jpg
2026-12-03 08:17:10 UTC  READINGS  places=1 letters=1 seen_sha256=1ad808c422446a2797a689904db452a2e6c21702aeea4448ee5e1b818f07bc33
2026-12-03 08:17:57 UTC  CROP  P07 P07_c01.jpg scan_box=91,207,192,351 size=491x700 on=page.jpg
2026-12-03 08:17:57 UTC  CROP  X01 X01_c01.jpg scan_box=990,2108,1421,2256 size=700x240 on=page.jpg
2026-12-03 08:18:50 UTC  APPLY  places=1 changed=0 page_sha256=355f07a0c470248e2a3dd9cc55f83e5bbacc6b566f8d3686e06f05e31be4f5ca answers_sha256=95f09adb4e6eda588dc6b412ab1b8c25842f3f85a8af45e581affee21d0f32a8 unknown_commands=0
2026-12-03 08:18:50 UTC  DONE  all conditions hold
2026-12-03 08:25:01 UTC  DONE  all conditions hold
```
