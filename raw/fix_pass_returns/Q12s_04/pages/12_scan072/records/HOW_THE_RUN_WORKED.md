# How the run worked: Q12s_04_12_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_04_12_072

Page: cote 12, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:55 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 15:56:53 UTC  CROP  P01 P01_c01.jpg scan_box=747,1574,1411,1661 size=700x92
2026-12-02 15:56:54 UTC  CROP  P01 P01_c02.jpg scan_box=34,1574,562,1691 size=700x155
2026-12-02 15:56:55 UTC  CROP  P01 P01_c03.jpg scan_box=465,999,592,1075 size=700x419
2026-12-02 15:57:36 UTC  READINGS  places=1 letters=1 seen_sha256=e86fd26bb29a525e8736b23f8210cea60b6c1b872b38f5c3bf7e31afec363be5
2026-12-02 16:00:00 UTC  APPLY  places=1 changed=1 page_sha256=629fd4f3802b22d9623c698c643c4b25803615dad996b18779d0ea8f4fd7a508 answers_sha256=5920e8bb6d8ace078d3dd5c83b1d892b050e2ab8ebeb572d56525e0199a2b6b2 unknown_commands=0
2026-12-02 16:00:00 UTC  DONE  all conditions hold
```
