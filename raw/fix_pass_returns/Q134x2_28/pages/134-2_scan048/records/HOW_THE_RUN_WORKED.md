# How the run worked: Q134x2_28_134-2_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_28_134-2_048

Page: cote 134-2, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:08 UTC  PLACES  places=7 pictures=1 his=0 placed_by_map=9
2026-12-03 18:08:51 UTC  CROP  P01 P01_c01.jpg scan_box=881,72,1014,162 size=700x474
2026-12-03 18:08:51 UTC  CROP  P02 P02_c01.jpg scan_box=1066,92,1208,168 size=700x375
2026-12-03 18:08:52 UTC  CROP  P06 P06_c01.jpg scan_box=1547,169,1675,218 size=700x268
2026-12-03 18:08:52 UTC  CROP  P06 P06_c02.jpg scan_box=170,206,275,254 size=700x320
2026-12-03 18:08:52 UTC  CROP  P08 P08_c01.jpg scan_box=1481,218,1557,266 size=700x442
2026-12-03 18:08:52 UTC  CROP  P09 P09_c01.jpg scan_box=1518,266,1591,318 size=700x499
2026-12-03 18:09:10 UTC  READINGS  places=7 letters=14 seen_sha256=166a25954658fd5454185a31dab9a889863ce82aef53f964a9e0c5e9422fdd1a
2026-12-03 18:09:57 UTC  CROP  X01 X01_c01.jpg scan_box=1468,220,1551,261 size=700x346 on=G01
2026-12-03 18:10:24 UTC  APPLY  places=7 changed=4 page_sha256=7381eac956f2546c558e9713a7e9a56c4db1ed44a7233971d47a6addc6f7b94b answers_sha256=dab8ef0384a9378c97c38883b9803b41ea7bddfe253b37f7ded4fab951497114 unknown_commands=0
2026-12-03 18:10:24 UTC  DONE  all conditions hold
2026-12-03 18:23:37 UTC  DONE  all conditions hold
```
