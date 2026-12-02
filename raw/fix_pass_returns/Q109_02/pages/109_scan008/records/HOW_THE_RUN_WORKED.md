# How the run worked: Q109_02_109_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q109_02_109_008

Page: cote 109, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 19:48:33 UTC.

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
2026-12-02 19:37:27 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 19:39:08 UTC  CROP  P01 P01_c01.jpg scan_box=497,114,1114,381 size=700x303
2026-12-02 19:39:09 UTC  CROP  P01 P01_c02.jpg scan_box=1207,27,1655,172 size=700x227 on=page.jpg
2026-12-02 19:39:10 UTC  CROP  P01 P01_c03.jpg scan_box=828,213,919,292 size=700x608
2026-12-02 19:41:01 UTC  READINGS  places=1 letters=2 seen_sha256=ad5b2f987871ab5716703ad74549be64183dcc47cdbff874fc82866a1657cb35
2026-12-02 19:48:00 UTC  APPLY  places=1 changed=1 page_sha256=575f2e701913d1065e172358d198aa846b4b5dbf00a0adfef280db8967bc503f answers_sha256=d850273863150709a6f8819cc4411d5706c1fdb0bce0030784ed3c88cbb6a3ed unknown_commands=0
2026-12-02 19:48:00 UTC  DONE  all conditions hold
2026-12-02 19:48:33 UTC  DONE  all conditions hold
```
