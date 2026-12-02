# How the run worked: Q112_01_112_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q112_01_112_002

Page: cote 112, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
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
2026-12-02 12:23:01 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 12:23:29 UTC  CROP  P01 P01_c01.jpg scan_box=1025,55,1410,151 size=700x175
2026-12-02 12:24:00 UTC  CROP  P02 P02_c01.jpg scan_box=22,426,89,597 size=274x700 on=page.jpg
2026-12-02 12:24:28 UTC  READINGS  places=1 letters=2 seen_sha256=f689d0d26d4ed6c44f27cd887b65b00dc4bc053e56fb12244507a5e071c6014e
2026-12-02 12:25:02 UTC  APPLY  places=1 changed=0 page_sha256=84c6a762df07f86643626cf23d2bd25360a96688cb8dcea463d2098d6812a4f1 answers_sha256=ac3c9b6faf44bc4fec4799a3fde2548cb4f56a05b4697f38b16a9a4eb3ceee0d unknown_commands=0
2026-12-02 12:25:02 UTC  DONE  all conditions hold
2026-12-02 13:09:27 UTC  DONE  all conditions hold
```
