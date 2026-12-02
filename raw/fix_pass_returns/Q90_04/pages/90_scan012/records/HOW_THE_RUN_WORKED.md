# How the run worked: Q90_04_90_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_04_90_012

Page: cote 90, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:56 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-02 13:20:24 UTC  CROP  P01 P01_c01.jpg scan_box=225,64,424,209 size=700x510 on=page.jpg
2026-12-02 13:20:24 UTC  CROP  P02 P02_c01.jpg scan_box=629,72,858,187 size=700x352 on=page.jpg
2026-12-02 13:20:24 UTC  CROP  P03 P03_c01.jpg scan_box=986,99,1123,159 size=700x307
2026-12-02 13:20:42 UTC  READINGS  places=3 letters=6 seen_sha256=2a14cd25d7f85d74f1d0b09f4f4a924f3c6ca0ae2ceb6f9663f43704ac125e01
2026-12-02 13:21:36 UTC  CROP  X01 X01_c01.jpg scan_box=503,171,988,316 size=700x209 on=page.jpg
2026-12-02 13:21:37 UTC  CROP  X02 X02_c01.jpg scan_box=278,300,645,449 size=700x284 on=page.jpg
2026-12-02 13:23:51 UTC  APPLY  places=3 changed=2 page_sha256=13a30742f0af16b5dab04e7f3699da28778861c6d9cff2eba22695835ef49d1b answers_sha256=0908ff45db998ec56cbae95b97e31ce3ecfdadbc761cb347fe6a05f1e2bb09b9 unknown_commands=0
2026-12-02 13:23:51 UTC  DONE  all conditions hold
2026-12-02 13:25:48 UTC  DONE  all conditions hold
```
