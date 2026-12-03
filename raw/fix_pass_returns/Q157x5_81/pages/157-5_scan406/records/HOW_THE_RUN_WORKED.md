# How the run worked: Q157x5_81_157-5_406

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_81_157-5_406

Page: cote 157-5, scan 406. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:36 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 15:34:27 UTC  CROP  P01 P01_c01.jpg scan_box=748,139,1408,369 size=700x244
2026-12-03 15:34:28 UTC  CROP  P01 P01_c02.jpg scan_box=1098,1161,1596,1502 size=700x479
2026-12-03 15:34:28 UTC  CROP  P01 P01_c03.jpg scan_box=293,1956,804,2288 size=700x455
2026-12-03 15:35:05 UTC  READINGS  places=1 letters=1 seen_sha256=aacacc52ccbc93110607e8310980a31ff5277021865702135ca818252b93fc94
2026-12-03 15:37:06 UTC  APPLY  places=1 changed=1 page_sha256=54cac51351b55edfaa34a364aaf608d6572c72ba7ce0ff0ff3383bb0946b4995 answers_sha256=5a6c45469c40578158b7446f822096fd2a505b1a7340a4925d28aac9c0f5fc48 unknown_commands=0
2026-12-03 15:37:06 UTC  DONE  all conditions hold
2026-12-03 15:55:01 UTC  DONE  all conditions hold
```
