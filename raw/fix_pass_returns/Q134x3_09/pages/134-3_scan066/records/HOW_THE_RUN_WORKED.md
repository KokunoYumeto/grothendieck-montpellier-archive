# How the run worked: Q134x3_09_134-3_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_09_134-3_066

Page: cote 134-3, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 2 |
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
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:36 UTC  PLACES  places=3 pictures=9 his=0 placed_by_map=36
2026-12-03 15:55:35 UTC  CROP  P07 P07_c01.jpg scan_box=1021,383,1411,478 size=700x171
2026-12-03 15:55:35 UTC  CROP  P25 P25_c01.jpg scan_box=1578,1540,1665,1610 size=700x563
2026-12-03 15:55:35 UTC  CROP  P34 P34_c01.jpg scan_box=1547,2018,1668,2073 size=700x318
2026-12-03 15:56:10 UTC  READINGS  places=3 letters=3 seen_sha256=9d7cdee187cfb66a6ddedc18e3b675cf88e3ed733fa19b35f329d57b13ea8c5d
2026-12-03 15:57:17 UTC  CROP  X01 X01_c01.jpg scan_box=365,389,618,492 size=700x285 on=G02
2026-12-03 15:57:17 UTC  CROP  X02 X02_c01.jpg scan_box=457,631,605,693 size=700x293 on=G02
2026-12-03 15:58:03 UTC  APPLY  places=3 changed=5 page_sha256=519b70029cd90e7824c38f99c614bc79215aad034dd131759ec95d00acab8a5e answers_sha256=cb5a340ece99bb9ef2a865df118bb143b83cb62d7b10d6ff33cbddd5f53fa27b unknown_commands=0
2026-12-03 15:58:03 UTC  DONE  all conditions hold
```
