# How the run worked: Q91_01_91_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_01_91_006

Page: cote 91, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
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

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:21 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 13:02:05 UTC  CROP  P01 P01_c01.jpg scan_box=3,1857,443,1976 size=700x189 on=page.jpg
2026-12-02 13:02:27 UTC  READINGS  places=1 letters=2 seen_sha256=13b80b820d2c7c3e8b8529bf310a8012f8c97983a6314f8d7a5c1d8e386f7a07
2026-12-02 13:02:53 UTC  APPLY  places=1 changed=1 page_sha256=621ec4d3a923b1c642fb0a76a6ea18b0d9ca74c78c3529626c4c7ab32fb6f5f5 answers_sha256=699e41b866d3d68ce34f1d0dff5316abbfaf0dfb62d73f397cf3e952211c73e4 unknown_commands=0
2026-12-02 13:02:53 UTC  DONE  all conditions hold
2026-12-02 13:27:14 UTC  DONE  all conditions hold
```
