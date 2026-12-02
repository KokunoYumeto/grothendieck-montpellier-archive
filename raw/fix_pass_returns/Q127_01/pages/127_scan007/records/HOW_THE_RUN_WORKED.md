# How the run worked: Q127_01_127_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_01_127_007

Page: cote 127, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:49 UTC.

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
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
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
2026-12-02 09:03:58 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=3
2026-12-02 09:04:18 UTC  CROP  P02 P02_c01.jpg scan_box=502,208,649,280 size=700x343
2026-12-02 09:04:18 UTC  CROP  P03 P03_c01.jpg scan_box=1209,185,1645,270 size=700x136
2026-12-02 09:04:37 UTC  READINGS  places=2 letters=3 seen_sha256=dfaba7fc808425f04f1dd32abc5d703d1f28386863ea498946b496dc46d6381d
2026-12-02 09:05:35 UTC  APPLY  places=2 changed=1 page_sha256=1b2c915921c4632fe242d17b96b1b06f57b86d0c3ff608ff0587c4a00bac00ed answers_sha256=334948167c54cb268107686ddf5c29390cc006078d69d25a659fde7bfbfd5a5b unknown_commands=0
2026-12-02 09:05:35 UTC  DONE  all conditions hold
2026-12-02 09:07:49 UTC  DONE  all conditions hold
```
