# How the run worked: Q157x5_24_157-5_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_24_157-5_124

Page: cote 157-5, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:44:28 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=14
2026-12-03 18:45:06 UTC  CROP  P06 P06_c01.jpg scan_box=1411,507,1619,617 size=700x370
2026-12-03 18:45:06 UTC  CROP  P09 P09_c01.jpg scan_box=778,1032,1174,1123 size=700x161
2026-12-03 18:45:07 UTC  CROP  P14 P14_c01.jpg scan_box=1043,2126,1156,2218 size=700x570
2026-12-03 18:45:31 UTC  READINGS  places=3 letters=3 seen_sha256=fbbacfb1e2da295b3d2f56923b6fd489f259f894045f82b45e4f0ffde7d4cfb2
2026-12-03 18:45:52 UTC  CROP  P06 P06_c02.jpg scan_box=287,695,569,793 size=700x243
2026-12-03 18:45:52 UTC  CROP  X01 X01_c01.jpg scan_box=462,123,554,170 size=700x358 on=G01
2026-12-03 18:45:52 UTC  CROP  X02 X02_c01.jpg scan_box=1180,1793,1261,1896 size=550x700 on=G05
2026-12-03 18:45:52 UTC  CROP  X03 X03_c01.jpg scan_box=969,1972,1429,2107 size=700x205 on=G05
2026-12-03 18:47:42 UTC  APPLY  places=3 changed=4 page_sha256=2d892f0b25295b8c4d5af08327a1407bf94173e8f876a5564b9409e29e5f4a0d answers_sha256=3914d66c09b732f1369708ba8695e1b8aacebf2aef8d1330e5b0724f5ac5ac16 unknown_commands=0
2026-12-03 18:47:42 UTC  DONE  all conditions hold
2026-12-03 18:49:04 UTC  DONE  all conditions hold
```
