# How the run worked: Q14_12_14_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_12_14_042

Page: cote 14, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:56 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=4
2026-12-02 12:59:52 UTC  CROP  P01 P01_c01.jpg scan_box=1333,269,1616,364 size=700x235
2026-12-02 12:59:52 UTC  CROP  P02 P02_c01.jpg scan_box=121,491,345,594 size=700x322
2026-12-02 12:59:52 UTC  CROP  P02 P02_c02.jpg scan_box=410,464,796,589 size=700x227
2026-12-02 12:59:53 UTC  CROP  P02 P02_c03.jpg scan_box=868,460,1267,575 size=700x202
2026-12-02 12:59:53 UTC  CROP  P04 P04_c01.jpg scan_box=1409,751,1659,859 size=700x302
2026-12-02 12:59:53 UTC  CROP  P05 P05_c01.jpg scan_box=34,578,358,769 size=700x413 on=page.jpg
2026-12-02 13:00:37 UTC  READINGS  places=4 letters=8 seen_sha256=bbbafd2b7238ca6473ab3b518bdf69ddafb74b64e1bb1197dbd1a53895d19b15
2026-12-02 13:01:38 UTC  APPLY  places=4 changed=1 page_sha256=dc2dc14ad9cd61504416228d0bdc8777389b70163b9656adf3e6d7caf54a4805 answers_sha256=db1775719a70f88b3e040ab80c01862ef7321ce8645c2f980d966f98ffc30969 unknown_commands=0
2026-12-02 13:01:38 UTC  DONE  all conditions hold
2026-12-02 13:05:53 UTC  DONE  all conditions hold
```
