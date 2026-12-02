# How the run worked: Q12s_02_12_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_02_12_030

Page: cote 12, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:20 UTC.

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
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:17 UTC  PLACES  places=2 pictures=4 his=0 placed_by_map=13
2026-12-02 15:59:58 UTC  CROP  P08 P08_c01.jpg scan_box=1167,1098,1253,1192 size=640x700
2026-12-02 15:59:58 UTC  CROP  P09 P09_c01.jpg scan_box=1404,1336,1538,1402 size=700x345
2026-12-02 15:59:58 UTC  CROP  X01 X01_c01.jpg scan_box=966,1802,1208,1899 size=700x281 on=G03
2026-12-02 15:59:58 UTC  CROP  X01 X01_c02.jpg scan_box=1251,1791,1449,1900 size=700x385 on=G03
2026-12-02 16:00:23 UTC  READINGS  places=2 letters=2 seen_sha256=e5dba53960da20b6684e4353d77974bcf79a677603fb9f7ecd6024b7410b4465
2026-12-02 16:01:20 UTC  APPLY  places=2 changed=2 page_sha256=23c0943f03eb215d8658ac69e1dbf7320870b4852aea8d2d2ba0a00a4da483ff answers_sha256=8053895521fc6bf54ee7300edd93569d1b35a7bd1d20843e1953365c02feffb6 unknown_commands=0
2026-12-02 16:01:20 UTC  DONE  all conditions hold
```
