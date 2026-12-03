# How the run worked: Q134x2_29_134-2_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_29_134-2_002

Page: cote 134-2, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:25 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-03 15:14:59 UTC  CROP  P01 P01_c01.jpg scan_box=687,54,1038,185 size=700x261
2026-12-03 15:14:59 UTC  CROP  P01 P01_c02.jpg scan_box=864,64,978,150 size=700x528
2026-12-03 15:14:59 UTC  CROP  P02 P02_c01.jpg scan_box=336,2372,443,2483 size=675x700 on=page.jpg
2026-12-03 15:14:59 UTC  CROP  P02 P02_c02.jpg scan_box=1548,297,1685,421 size=700x634 on=page.jpg
2026-12-03 15:15:42 UTC  READINGS  places=2 letters=2 seen_sha256=94d41c18c2e667333005a4084c54eb063c44b75dd8180ba0d5867350103dfd27
2026-12-03 15:16:34 UTC  APPLY  places=2 changed=1 page_sha256=2ef64d0f233739655e9fa8a61e624936d54d7ed7cc2e3d51cbe4c4cc3f13314f answers_sha256=b36af6a4897bea4e93ee72111eb5e945314f93036b4ba9269e38b50e9b74b9bc unknown_commands=0
2026-12-03 15:16:35 UTC  DONE  all conditions hold
2026-12-03 15:18:41 UTC  DONE  all conditions hold
```
