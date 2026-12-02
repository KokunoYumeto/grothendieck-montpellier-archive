# How the run worked: Q91_01_91_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_01_91_003

Page: cote 91, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:14 UTC.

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
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:44 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=6
2026-12-02 12:47:21 UTC  CROP  P02 P02_c01.jpg scan_box=1481,265,1713,338 size=700x220
2026-12-02 12:47:21 UTC  CROP  P04 P04_c01.jpg scan_box=1439,557,1604,590 size=700x140
2026-12-02 12:47:54 UTC  READINGS  places=2 letters=4 seen_sha256=3825e369c5689d10793b2ad89f62fcd0c16a416ed1ce0cd31b927c74fba363dd
2026-12-02 12:48:43 UTC  APPLY  places=2 changed=1 page_sha256=66f454849d2be5008eb831866d46b23752f79441e8017a0fa8397ebed1166244 answers_sha256=9a41a2fbed9cd3eb6d0af44ff79c70c06d8bcfa055cfa42acccd5e94af269def unknown_commands=0
2026-12-02 12:48:43 UTC  DONE  all conditions hold
2026-12-02 13:26:16 UTC  DONE  all conditions hold
2026-12-02 13:27:14 UTC  DONE  all conditions hold
```
