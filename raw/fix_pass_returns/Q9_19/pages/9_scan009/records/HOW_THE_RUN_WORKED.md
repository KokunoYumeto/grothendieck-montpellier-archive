# How the run worked: Q9_19_9_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_19_9_009

Page: cote 9, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:09 UTC.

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
2026-12-02 12:47:18 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 12:50:47 UTC  CROP  P01 P01_c01.jpg scan_box=311,1962,754,2070 size=700x171
2026-12-02 12:50:48 UTC  CROP  P01 P01_c02.jpg scan_box=795,819,1249,948 size=700x199
2026-12-02 12:50:48 UTC  CROP  P01 P01_c03.jpg scan_box=18,214,533,386 size=700x234
2026-12-02 12:53:20 UTC  READINGS  places=1 letters=2 seen_sha256=ee56a63942b1d23cbcae30ba8c8d508c20674ae80bdb60daf3fc08da2eb0bcad
2026-12-02 12:58:18 UTC  APPLY  places=1 changed=1 page_sha256=2a1d03e187be9b6bb76a804f7193d1eac6bd5209dd4e65119bc74d25985f5efb answers_sha256=d0de5a5c3f0add5eff3252105b0dc63d524334b29df7996da66ead4fc07067fc unknown_commands=0
2026-12-02 12:58:18 UTC  DONE  all conditions hold
2026-12-02 12:59:09 UTC  DONE  all conditions hold
```
