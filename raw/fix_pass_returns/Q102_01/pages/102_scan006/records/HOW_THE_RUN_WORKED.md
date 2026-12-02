# How the run worked: Q102_01_102_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_01_102_006

Page: cote 102, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:13 UTC.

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
| a letter | 1 |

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
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:18 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 08:38:48 UTC  CROP  P01 P01_c01.jpg scan_box=563,138,815,218 size=700x222
2026-12-02 08:39:10 UTC  READINGS  places=1 letters=2 seen_sha256=e2ef6605323a26727f443484c35f72c1372de7178ad5d536905e3bdd9e065e43
2026-12-02 08:39:37 UTC  APPLY  places=1 changed=0 page_sha256=a80c53b6210632c747ef698ae62e90819099395877e8cc94fee40da5fcd28903 answers_sha256=dd9ecbdce4a3c7f8ba7b2bcfece6c64e79d0ca14b9950af07f6141d0ea15cfc5 unknown_commands=0
2026-12-02 08:39:37 UTC  DONE  all conditions hold
2026-12-02 08:48:13 UTC  DONE  all conditions hold
```
