# How the run worked: Q119_04_119_261

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_04_119_261

Page: cote 119, scan 261. Written by tools/done.py from out/progress.log, 2026-12-03 08:18:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:10:28 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=7
2026-12-03 08:11:03 UTC  CROP  P01 P01_c01.jpg scan_box=1447,587,1565,637 size=700x297
2026-12-03 08:11:03 UTC  CROP  P06 P06_c01.jpg scan_box=942,1818,1043,1874 size=700x388
2026-12-03 08:11:03 UTC  CROP  P03 P03_c01.jpg scan_box=1319,836,1523,889 size=700x182 on=G02
2026-12-03 08:11:40 UTC  READINGS  places=6 letters=11 seen_sha256=23e60f0e1b34e459b40da9d1f7b2db48fc97572bb7d25d8c49811e98c559a600
2026-12-03 08:12:11 UTC  CROP  X01 X01_c01.jpg scan_box=258,1544,651,1606 size=700x110 on=page.jpg
2026-12-03 08:12:38 UTC  APPLY  places=6 changed=1 page_sha256=1dd2b1cbd70e8de33988ce30c0dfef17eb65510f0f9b60c71603a79aa2e4befa answers_sha256=256bdb0802a8e1eb04b6c8326b40747f4d35505c64ae9ef3f352366d2d2767a1 unknown_commands=0
2026-12-03 08:12:38 UTC  DONE  all conditions hold
2026-12-03 08:18:40 UTC  DONE  all conditions hold
```
