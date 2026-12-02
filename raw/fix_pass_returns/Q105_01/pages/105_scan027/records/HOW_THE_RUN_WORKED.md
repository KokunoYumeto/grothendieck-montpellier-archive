# How the run worked: Q105_01_105_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_01_105_027

Page: cote 105, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:36 UTC.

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

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:07 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 11:43:04 UTC  CROP  P01 P01_c01.jpg scan_box=1072,497,1389,647 size=700x331
2026-12-02 11:43:04 UTC  CROP  P01 P01_c02.jpg scan_box=1492,471,1978,636 size=700x238
2026-12-02 11:43:05 UTC  CROP  P01 P01_c03.jpg scan_box=1268,2488,2139,2765 size=700x223
2026-12-02 11:43:53 UTC  READINGS  places=1 letters=2 seen_sha256=2298ec9cd00ab978dbe30ee77c0d2f644faaf86c172470c642a3962ff813dfd9
2026-12-02 11:46:04 UTC  APPLY  places=1 changed=1 page_sha256=20cbf6d8dbfa1399397ce5a7ac84e597f5a32223b8b1ff87c107291bbe65ffd8 answers_sha256=0d1eb95cb126d6a793d48eb591a076c35a24e74355d7550c164a5226e29a87fb unknown_commands=0
2026-12-02 11:46:04 UTC  DONE  all conditions hold
2026-12-02 12:15:36 UTC  DONE  all conditions hold
```
