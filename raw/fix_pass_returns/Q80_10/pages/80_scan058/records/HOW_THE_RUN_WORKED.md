# How the run worked: Q80_10_80_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_10_80_058

Page: cote 80, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 13:38:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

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
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:33 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=0
2026-12-02 12:54:46 UTC  CROP  P01 P01_c01.jpg scan_box=256,187,380,307 size=700x677 on=page.jpg
2026-12-02 12:54:46 UTC  CROP  P02 P02_c01.jpg scan_box=129,192,305,244 size=700x207 on=page.jpg
2026-12-02 12:55:11 UTC  READINGS  places=2 letters=4 seen_sha256=45c9d33f3b5e0e163d8b48c2e5cb0a43fef1cafa6f11dfc8ab172bf96ec0098b
2026-12-02 12:55:30 UTC  CROP  P02 P02_c02.jpg scan_box=561,204,610,241 size=700x529 on=page.jpg
2026-12-02 12:56:00 UTC  APPLY  places=2 changed=0 page_sha256=bf564121553b1914e41911f20b1d703ec7bbcbf2a759d56d2eb4862aea2a90ce answers_sha256=ed25893e782d235042b27edb3cf6c90cf4a592582f55daad1430628f3c6b9516 unknown_commands=0
2026-12-02 12:56:01 UTC  DONE  all conditions hold
2026-12-02 13:38:08 UTC  DONE  all conditions hold
```
