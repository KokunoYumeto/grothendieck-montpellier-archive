# How the run worked: Q109_01_109_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q109_01_109_004

Page: cote 109, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 19:35:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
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
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:50 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-02 19:33:46 UTC  CROP  P01 P01_c01.jpg scan_box=84,117,134,188 size=493x700
2026-12-02 19:33:47 UTC  CROP  P01 P01_c02.jpg scan_box=177,114,359,179 size=700x250
2026-12-02 19:33:48 UTC  CROP  P02 P02_c01.jpg scan_box=79,283,200,391 size=700x625 on=page.jpg
2026-12-02 19:34:28 UTC  READINGS  places=2 letters=4 seen_sha256=55f8716cc04ba330520b6548a1582a0cf8df0995c711c19d1e90dc24064479f7
2026-12-02 19:35:23 UTC  APPLY  places=2 changed=2 page_sha256=4d4cc3c79999dfc4e257ea75375bd7cb295779a4adc026c6cd327ecb80439a69 answers_sha256=d823ad338d4fcf63fbff928f628214d7670c6468e75fd525b9d211636c06cc8d unknown_commands=0
2026-12-02 19:35:24 UTC  DONE  all conditions hold
```
