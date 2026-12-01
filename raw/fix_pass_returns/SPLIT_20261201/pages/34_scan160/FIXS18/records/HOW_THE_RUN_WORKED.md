# How the run worked: FIXS18_34_160

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS18_34_160

Page: cote 34, scan 160. Written by tools/done.py from out/progress.log, 2026-12-01 15:28:10 UTC.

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
| a letter | 2 |
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:13:39 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=3
2026-12-01 15:14:00 UTC  CROP  P01 P01_c01.jpg scan_box=602,46,727,116 size=700x392
2026-12-01 15:14:00 UTC  CROP  P11 P11_c01.jpg scan_box=690,1304,777,1376 size=700x579
2026-12-01 15:14:01 UTC  CROP  P12 P12_c01.jpg scan_box=985,1279,1385,1376 size=700x170
2026-12-01 15:14:05 UTC  READINGS  places=3 letters=6 seen_sha256=b9f3131de0bf20e41380469c322b719cd35f072a15e7cbedab4eafb9b14ef61a
2026-12-01 15:14:42 UTC  APPLY  places=3 changed=1 page_sha256=dc386585e5a0fb50ea45d81213856c134972e99df004e43115e106f573adf992 answers_sha256=daec91ed8ffbf0df07f9860cb6a85d83309a36e8b3a2f1bdcc23b62d48b02c3b unknown_commands=0
2026-12-01 15:14:43 UTC  DONE  all conditions hold
2026-12-01 15:28:10 UTC  DONE  all conditions hold
```
