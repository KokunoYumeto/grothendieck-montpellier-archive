# How the run worked: Q119_04_119_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_04_119_262

Page: cote 119, scan 262. Written by tools/done.py from out/progress.log, 2026-12-03 08:18:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 6 |

| decided by | places |
|---|---|
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:12:38 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=6
2026-12-03 08:13:14 UTC  CROP  P04 P04_c01.jpg scan_box=1280,1080,1445,1140 size=700x255
2026-12-03 08:13:42 UTC  READINGS  places=6 letters=12 seen_sha256=b434a808055de81345aafc72c85253931f98a109360154cbd272038019f06e58
2026-12-03 08:14:23 UTC  CROP  X01 X01_c01.jpg scan_box=1027,1086,1175,1138 size=700x246 on=G04
2026-12-03 08:14:53 UTC  APPLY  places=6 changed=1 page_sha256=035a981db545f5ea5259468a4ac12c294d00546cd3ad02683597f53b1721d748 answers_sha256=f95a9747cd4676e951e05911019fe457fcf1f9b3fbdfb5e20c0f47e6d562c544 unknown_commands=0
2026-12-03 08:14:53 UTC  DONE  all conditions hold
2026-12-03 08:18:40 UTC  DONE  all conditions hold
```
