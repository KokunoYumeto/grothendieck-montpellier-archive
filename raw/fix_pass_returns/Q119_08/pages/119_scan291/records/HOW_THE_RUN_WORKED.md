# How the run worked: Q119_08_119_291

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_08_119_291

Page: cote 119, scan 291. Written by tools/done.py from out/progress.log, 2026-12-03 08:27:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:24:32 UTC  PLACES  places=3 pictures=8 his=0 placed_by_map=32
2026-12-03 08:25:35 UTC  CROP  P27 P27_c01.jpg scan_box=1403,1867,1486,1921 size=700x455
2026-12-03 08:25:35 UTC  CROP  P29 P29_c01.jpg scan_box=363,2021,434,2078 size=700x562
2026-12-03 08:25:35 UTC  CROP  P32 P32_c01.jpg scan_box=816,2140,898,2203 size=700x538
2026-12-03 08:26:05 UTC  READINGS  places=3 letters=3 seen_sha256=fd6394df1d2ad4817884b7fc3337216862a982b510d09f845d41356ac66ae064
2026-12-03 08:27:34 UTC  APPLY  places=3 changed=3 page_sha256=9b0a2771a8b0c6b42d71f9d254a2a7206ba370e5575f412bb132c782e90f09b9 answers_sha256=eceaceaaab2433362e1900cb25205db17b0f0f6b185f67cd1d38cb677b286a3c unknown_commands=0
2026-12-03 08:27:34 UTC  DONE  all conditions hold
```
