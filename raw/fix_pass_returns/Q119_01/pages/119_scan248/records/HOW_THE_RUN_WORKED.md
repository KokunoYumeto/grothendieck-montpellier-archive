# How the run worked: Q119_01_119_248

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_01_119_248

Page: cote 119, scan 248. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:41:55 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=4
2026-12-02 19:42:20 UTC  CROP  P04 P04_c01.jpg scan_box=1003,1796,1096,1862 size=700x497
2026-12-02 19:42:20 UTC  CROP  X01 X01_c01.jpg scan_box=30,2028,183,2127 size=700x453 on=page.jpg
2026-12-02 19:42:36 UTC  READINGS  places=3 letters=6 seen_sha256=6be231f915eea458904c29201f57b2f002f54c946d6aac048f04be7f0be24d9c
2026-12-02 19:43:48 UTC  APPLY  places=3 changed=1 page_sha256=cb1e9d8c802e366fce1da641296d5f385f95304903d161ea8839b9f230e9f0de answers_sha256=8deaa0f120e6e7fe9c7030417af640cc58e2ca9a18636a956e7a99978ebeb1ec unknown_commands=0
2026-12-02 19:43:49 UTC  DONE  all conditions hold
2026-12-02 19:44:33 UTC  DONE  all conditions hold
```
