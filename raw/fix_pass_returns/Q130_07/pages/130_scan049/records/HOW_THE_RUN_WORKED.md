# How the run worked: Q130_07_130_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_07_130_049

Page: cote 130, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 08:22:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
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
2026-12-03 08:20:02 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=2
2026-12-03 08:20:32 UTC  CROP  P02 P02_c01.jpg scan_box=1141,205,1201,324 size=353x700
2026-12-03 08:20:32 UTC  CROP  P02 P02_c02.jpg scan_box=1253,211,1460,305 size=700x318
2026-12-03 08:20:54 UTC  READINGS  places=1 letters=1 seen_sha256=5a5c44003f584f0a4ff2cdef633b97433f98c17eea940f0450531b06904c85a9
2026-12-03 08:21:59 UTC  APPLY  places=1 changed=1 page_sha256=8a9af53d55501e5f7a8736c0548f114cf2ad64d868c9de26c4485be3b3c12c26 answers_sha256=b22f9b00e0995b3f6d6fcf112b7ac793d134e664f06540f3bd0f8c67bfd44fa9 unknown_commands=0
2026-12-03 08:21:59 UTC  DONE  all conditions hold
2026-12-03 08:22:33 UTC  DONE  all conditions hold
```
