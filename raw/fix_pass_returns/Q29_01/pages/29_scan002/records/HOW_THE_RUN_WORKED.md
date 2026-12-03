# How the run worked: Q29_01_29_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_01_29_002

Page: cote 29, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:15:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:09 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 15:14:49 UTC  CROP  P01 P01_c01.jpg scan_box=1328,107,1736,202 size=700x163
2026-12-03 15:15:01 UTC  READINGS  places=1 letters=2 seen_sha256=0f906a47adb961d479cd29f58ec73911ff8738653f032cefd8a6c562acbb204c
2026-12-03 15:15:25 UTC  APPLY  places=1 changed=0 page_sha256=43b1be1932b90db5ec87e1dea15a9671ef047f84b0418ed4638cbf0d15ec55fa answers_sha256=c34f8e7d61432078ac960d923a6975e9340734eee0d15f8bebce32cb5b1811b0 unknown_commands=0
2026-12-03 15:15:25 UTC  DONE  all conditions hold
```
