# How the run worked: Q123_04_123_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_04_123_039

Page: cote 123, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| SKELETON | 1 |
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
2026-12-03 12:18:37 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=2
2026-12-03 12:19:49 UTC  CROP  P01 P01_c01.jpg scan_box=467,14,780,172 size=700x353
2026-12-03 12:19:49 UTC  CROP  P01 P01_c02.jpg scan_box=17,283,238,510 size=681x700
2026-12-03 12:19:50 UTC  CROP  P02 P02_c01.jpg scan_box=385,1062,558,1262 size=606x700
2026-12-03 12:19:50 UTC  CROP  P02 P02_c02.jpg scan_box=758,1132,1001,1365 size=700x671
2026-12-03 12:19:50 UTC  CROP  P03 P03_c01.jpg scan_box=1280,243,1653,359 size=700x218 on=G01
2026-12-03 12:21:18 UTC  READINGS  places=3 letters=5 seen_sha256=c4447d95ba5cfcd65451c18cd53e48ff4ca3bb4cb871f2a3a26e68eaf0b6f87e
2026-12-03 12:22:53 UTC  APPLY  places=3 changed=3 page_sha256=c40f55015e139e694fa7cc61280a8f6c8f9ecb8925cf360a501ab67d825d1326 answers_sha256=c2df5cc7d6aa3d3034d1b5a7113deee34a545b52ee48748fcda33cdaa500614a unknown_commands=0
2026-12-03 12:22:53 UTC  DONE  all conditions hold
2026-12-03 12:25:53 UTC  APPLY  places=3 changed=3 page_sha256=c40f55015e139e694fa7cc61280a8f6c8f9ecb8925cf360a501ab67d825d1326 answers_sha256=c2df5cc7d6aa3d3034d1b5a7113deee34a545b52ee48748fcda33cdaa500614a unknown_commands=0
2026-12-03 12:25:53 UTC  DONE  all conditions hold
2026-12-03 12:32:38 UTC  DONE  all conditions hold
```
