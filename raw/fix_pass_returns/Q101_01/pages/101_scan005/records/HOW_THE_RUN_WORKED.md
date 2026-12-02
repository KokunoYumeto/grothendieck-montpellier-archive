# How the run worked: Q101_01_101_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_01_101_005

Page: cote 101, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:55 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=5
2026-12-02 12:39:29 UTC  CROP  P01 P01_c01.jpg scan_box=285,83,723,206 size=700x197
2026-12-02 12:39:29 UTC  CROP  P01 P01_c02.jpg scan_box=397,222,721,374 size=700x328
2026-12-02 12:39:30 UTC  CROP  P01 P01_c03.jpg scan_box=802,203,1310,349 size=700x201
2026-12-02 12:39:30 UTC  CROP  P02 P02_c01.jpg scan_box=938,441,1070,506 size=700x345
2026-12-02 12:39:30 UTC  CROP  P03 P03_c01.jpg scan_box=854,521,1169,636 size=700x256
2026-12-02 12:39:31 UTC  CROP  P04 P04_c01.jpg scan_box=302,712,758,821 size=700x167
2026-12-02 12:39:31 UTC  CROP  P04 P04_c02.jpg scan_box=920,833,1488,984 size=700x186
2026-12-02 12:39:32 UTC  CROP  P06 P06_c01.jpg scan_box=47,276,308,830 size=330x700 on=page.jpg
2026-12-02 12:40:19 UTC  READINGS  places=5 letters=10 seen_sha256=3afcfe5fdb68e2ad124572a5c51a0d85b605ca5246fc12f1a1eefc7f7d3726c6
2026-12-02 12:41:41 UTC  APPLY  places=5 changed=4 page_sha256=e1967ef7910bf12ca6ffb330eeb4ffaf0405d4f73ee1a8b78ed96aa64ca9946b answers_sha256=82d3d9a9f0588759a14341cfc8b5caa8a1f8f4117d6c65bce88bd389739e3f8e unknown_commands=0
2026-12-02 12:41:41 UTC  DONE  all conditions hold
2026-12-02 12:55:14 UTC  DONE  all conditions hold
```
