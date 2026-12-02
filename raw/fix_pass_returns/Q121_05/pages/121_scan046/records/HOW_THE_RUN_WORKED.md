# How the run worked: Q121_05_121_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_05_121_046

Page: cote 121, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:21 UTC.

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
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:18 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 09:11:06 UTC  CROP  P01 P01_c01.jpg scan_box=367,193,455,276 size=700x660
2026-12-02 09:11:06 UTC  CROP  P02 P02_c01.jpg scan_box=1261,214,1346,283 size=700x568
2026-12-02 09:11:36 UTC  READINGS  places=2 letters=4 seen_sha256=a648a969549bae223585733b14e8eeea29e4bcd28cf64e46d528f848e25f1935
2026-12-02 09:13:48 UTC  APPLY  places=2 changed=1 page_sha256=c21f86cfdad7de94be515c108c2e2900dcafe013349681cd3247d37f2f09b08d answers_sha256=bb204ea7ddb9e1008ce441dad6f891c1c2d5ce2c8f6983765c2802a94dc45d38 unknown_commands=0
2026-12-02 09:13:48 UTC  DONE  all conditions hold
2026-12-02 09:15:21 UTC  DONE  all conditions hold
```
