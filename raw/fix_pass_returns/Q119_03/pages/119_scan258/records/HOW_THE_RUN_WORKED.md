# How the run worked: Q119_03_119_258

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_03_119_258

Page: cote 119, scan 258. Written by tools/done.py from out/progress.log, 2026-12-02 19:45:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:39:52 UTC  PLACES  places=1 pictures=3 his=0 placed_by_map=3
2026-12-02 19:40:16 UTC  CROP  P01 P01_c01.jpg scan_box=1270,847,1558,903 size=700x136
2026-12-02 19:40:16 UTC  CROP  P03 P03_c01.jpg scan_box=1444,1826,1574,1885 size=700x318
2026-12-02 19:40:30 UTC  READINGS  places=1 letters=2 seen_sha256=9f48803fcce6e47a8e8ab5c19510e4286b23f05327f31cb4f8d2a3f94afd6177
2026-12-02 19:40:51 UTC  CROP  P03 P03_c02.jpg scan_box=30,2030,164,2134 size=700x543 on=page.jpg
2026-12-02 19:41:04 UTC  APPLY  places=1 changed=0 page_sha256=127b57464e79782f284e81c48dc4f64db4b0c31a536932a706ae8f51df815529 answers_sha256=f10515da2a5020703b71a327d47e8d2cc330bb85bdeb5ddfda7d4ef3c9e78c1c unknown_commands=0
2026-12-02 19:41:04 UTC  DONE  all conditions hold
2026-12-02 19:45:16 UTC  DONE  all conditions hold
```
