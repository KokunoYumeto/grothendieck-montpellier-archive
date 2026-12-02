# How the run worked: Q26sm_04_26_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q26sm_04_26_006

Page: cote 26, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:38 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 15:50:27 UTC  CROP  P01 P01_c01.jpg scan_box=567,256,820,393 size=700x379
2026-12-02 15:50:27 UTC  CROP  P01 P01_c02.jpg scan_box=934,581,1151,694 size=700x365
2026-12-02 15:50:27 UTC  CROP  P01 P01_c03.jpg scan_box=584,668,842,774 size=700x288
2026-12-02 15:50:27 UTC  CROP  P01 P01_c04.jpg scan_box=975,734,1179,834 size=700x343
2026-12-02 15:51:24 UTC  READINGS  places=1 letters=1 seen_sha256=f6ac10709b42e08fa1c7b94eb1615f667eab42e8f29127f50de9f6ec1baa6b58
2026-12-02 15:53:07 UTC  APPLY  places=1 changed=1 page_sha256=fe85c9fc92aa2d024e08ffa4e6e9c1d6acc1b4e7701484632e347181f8fadeaf answers_sha256=6b3b4ec1e8df55f8e4b54e6625d480f451b598a77c9ecab878157ee163786b64 unknown_commands=0
2026-12-02 15:53:07 UTC  DONE  all conditions hold
```
