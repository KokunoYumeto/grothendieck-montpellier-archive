# How the run worked: Q119_04_119_263

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_04_119_263

Page: cote 119, scan 263. Written by tools/done.py from out/progress.log, 2026-12-03 08:18:40 UTC.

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
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:14:53 UTC  PLACES  places=1 pictures=3 his=0 placed_by_map=6
2026-12-03 08:15:19 UTC  CROP  P04 P04_c01.jpg scan_box=351,1343,448,1409 size=700x476
2026-12-03 08:15:19 UTC  CROP  P01 P01_c01.jpg scan_box=913,540,1358,586 size=700x72 on=G01
2026-12-03 08:15:46 UTC  READINGS  places=1 letters=2 seen_sha256=d50da4f143f9256eb599075d9a53b4c7c0fc797b23b0af203d53193469b6d4eb
2026-12-03 08:16:08 UTC  APPLY  places=1 changed=0 page_sha256=ced880b505be6a5785e2a664e5c25f9486226e81ac2713a858a9a65d18f044eb answers_sha256=9c344336cbd8019520ea09a81e640d016d6b8f29fa9b795a27b1ec6e56feb4fa unknown_commands=0
2026-12-03 08:16:08 UTC  DONE  all conditions hold
2026-12-03 08:18:40 UTC  DONE  all conditions hold
```
