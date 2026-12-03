# How the run worked: Q57_42_57_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_42_57_014

Page: cote 57, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 18:30:15 UTC.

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
| mine | 1 |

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
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:28:22 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 18:28:40 UTC  CROP  P01 P01_c01.jpg scan_box=1341,264,1496,363 size=700x447 on=page.jpg
2026-12-03 18:28:40 UTC  CROP  X01 X01_c01.jpg scan_box=59,51,277,241 size=700x610 on=page.jpg
2026-12-03 18:28:40 UTC  CROP  X02 X02_c01.jpg scan_box=23,2085,150,2184 size=700x546 on=page.jpg
2026-12-03 18:28:51 UTC  READINGS  places=1 letters=1 seen_sha256=fac8d2dfca30b26f53e349db952ef53c94ea26f23f617d33a0727fc1b945c1ae
2026-12-03 18:29:47 UTC  APPLY  places=1 changed=1 page_sha256=8578ac7b29b5d2ad61878afb2338401f206ece9c8f7f673cb85680732349e617 answers_sha256=f28eeeffd3fc6983b7115a4f5ce2c7c64ccfb4ad051846d54258d7fcf6de7560 unknown_commands=0
2026-12-03 18:29:47 UTC  DONE  all conditions hold
2026-12-03 18:30:15 UTC  DONE  all conditions hold
```
