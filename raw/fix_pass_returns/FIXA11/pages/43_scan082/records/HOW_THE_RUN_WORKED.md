# How the run worked: FIXA11_43_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA11_43_082

Page: cote 43, scan 82. Written by tools/done.py from out/progress.log, 2026-12-01 11:06:01 UTC.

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

## The log

```
2026-12-01 10:45:43 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=0
2026-12-01 10:46:07 UTC  CROP  P01 P01_c01.jpg scan_box=404,89,594,229 size=700x516
2026-12-01 10:46:07 UTC  CROP  P01 P01_c02.jpg scan_box=912,73,1195,329 size=700x633
2026-12-01 10:46:08 UTC  CROP  P01 P01_c03.jpg scan_box=1233,97,1586,235 size=700x274
2026-12-01 10:46:27 UTC  READINGS  places=1 letters=2 seen_sha256=0fb35e0795a5bef87c9b24fcc48c62ecd44822ddfdb76b7dfc98706c261e351b
2026-12-01 10:46:57 UTC  APPLY  places=1 changed=1 page_sha256=f02e7a65aac567e6e7dfb2b1ff1a31fd8bb54b3fbadfb828d8f56bc412119847 answers_sha256=0392cd522104c25a10174efc7659285dd98d0cbafd569916fa3bf8184723677f unknown_commands=0
2026-12-01 10:47:22 UTC  DONE  all conditions hold
2026-12-01 11:06:01 UTC  DONE  all conditions hold
```
