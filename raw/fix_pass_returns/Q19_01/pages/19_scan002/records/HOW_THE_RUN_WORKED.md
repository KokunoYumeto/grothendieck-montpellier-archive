# How the run worked: Q19_01_19_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_01_19_002

Page: cote 19, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 10:05:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:24 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 09:23:09 UTC  CROP  P01 P01_c01.jpg scan_box=1481,67,1685,123 size=700x192
2026-12-02 09:23:10 UTC  CROP  X01 X01_c01.jpg scan_box=606,204,792,307 size=700x388 on=page.jpg
2026-12-02 09:23:58 UTC  READINGS  places=2 letters=4 seen_sha256=8700cab9a7fc3c7564565eadc3fcbbd12f763653f65a7d36d1b30fdb5ca396cd
2026-12-02 09:24:49 UTC  APPLY  places=2 changed=0 page_sha256=cedde3f711b418aa2a8070689dcc350750b3cfca91e55c0d44aefd93e1b3fb1f answers_sha256=edf7fee275384dc3977095e907ae1592a5de74da19e30bbe7ac5c1062d395890 unknown_commands=0
2026-12-02 09:24:49 UTC  DONE  all conditions hold
2026-12-02 10:05:13 UTC  DONE  all conditions hold
```
