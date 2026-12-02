# How the run worked: Q23_07_23_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_07_23_059

Page: cote 23, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:49:20 UTC.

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
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:35:30 UTC  PLACES  places=2 pictures=3 his=0 placed_by_map=3
2026-12-02 13:36:09 UTC  CROP  P01 P01_c01.jpg scan_box=404,46,652,166 size=700x339
2026-12-02 13:36:10 UTC  CROP  P03 P03_c01.jpg scan_box=415,1037,478,1102 size=678x700
2026-12-02 13:36:10 UTC  CROP  X01 X01_c01.jpg scan_box=211,151,893,394 size=700x249 on=page.jpg
2026-12-02 13:36:10 UTC  CROP  X02 X02_c01.jpg scan_box=817,637,1523,821 size=700x182 on=page.jpg
2026-12-02 13:36:44 UTC  READINGS  places=2 letters=4 seen_sha256=c213f2b1a744c06337360d5e6f134aaa2d9adbe5b832439119518994940caed8
2026-12-02 13:37:18 UTC  APPLY  places=2 changed=1 page_sha256=bc2add51d0db93158a8b3f3fe051c45b17b69d50b37edb7493429ed10a67987c answers_sha256=e3d04ceae09ab44627e1bbf47cdcc8f74f8af60beecec94510f91fb29895e952 unknown_commands=0
2026-12-02 13:37:18 UTC  DONE  all conditions hold
2026-12-02 13:49:20 UTC  DONE  all conditions hold
```
