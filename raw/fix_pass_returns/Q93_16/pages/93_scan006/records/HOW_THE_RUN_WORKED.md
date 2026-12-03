# How the run worked: Q93_16_93_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_16_93_006

Page: cote 93, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:26:34 UTC  PLACES  places=1 pictures=6 his=0 placed_by_map=13
2026-12-03 08:27:07 UTC  CROP  P01 P01_c01.jpg scan_box=788,267,955,346 size=700x331
2026-12-03 08:27:07 UTC  CROP  P01 P01_c02.jpg scan_box=522,270,674,345 size=700x345
2026-12-03 08:27:07 UTC  CROP  P14 P14_c01.jpg scan_box=141,985,197,1046 size=643x700 on=G03
2026-12-03 08:27:07 UTC  CROP  P09 P09_c01.jpg scan_box=1112,980,1196,1030 size=700x417 on=G03
2026-12-03 08:27:33 UTC  READINGS  places=1 letters=1 seen_sha256=389f227d1a9394b6b619f5f5991fa848eed69ad7fa169f7eef8ba262978f0ae3
2026-12-03 08:28:13 UTC  APPLY  places=1 changed=1 page_sha256=6f27544b3d9caee210f41bb479f0fff2e9816f0d5fc43e1669a40d5dcb16ad42 answers_sha256=cafd9d862ae5004e215c290c564f1e86a6bb99b72623e223c15cd7e90ab371b9 unknown_commands=0
2026-12-03 08:28:13 UTC  DONE  all conditions hold
```
