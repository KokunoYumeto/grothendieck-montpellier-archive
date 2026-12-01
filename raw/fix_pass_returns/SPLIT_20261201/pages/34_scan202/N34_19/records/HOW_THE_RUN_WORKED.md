# How the run worked: N34_19_34_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_19_34_202

Page: cote 34, scan 202. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:45 UTC.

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
| mine | 2 |

| decided by | places |
|---|---|
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:54:53 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=3
2026-12-01 17:55:03 UTC  CROP  P01 P01_c01.jpg scan_box=1336,321,1437,380 size=700x409
2026-12-01 17:55:04 UTC  CROP  P03 P03_c01.jpg scan_box=999,447,1111,523 size=700x475
2026-12-01 17:55:14 UTC  READINGS  places=2 letters=2 seen_sha256=10aa7777ed54cf5ca7d5e99680d1bedae80d3b86cd10d3e577c2e8494cd7add9
2026-12-01 17:55:30 UTC  APPLY  places=2 changed=2 page_sha256=ee68f865bf4d674fdb527b9624254a020e17b3f4c16ff43e4a0fe02cc61f7f97 answers_sha256=7941bbfc10b9dc19c910cf8479a1dcfc6db773d98ff77964a0f0b9476fd23596 unknown_commands=0
2026-12-01 17:55:30 UTC  DONE  all conditions hold
2026-12-01 18:26:45 UTC  DONE  all conditions hold
```
