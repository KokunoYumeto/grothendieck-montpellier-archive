# How the run worked: Q93_16_93_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_16_93_009

Page: cote 93, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 08:36:42 UTC.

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
| mine | 3 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:31:42 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=17
2026-12-03 08:32:21 UTC  CROP  P04 P04_c01.jpg scan_box=326,460,417,512 size=700x400
2026-12-03 08:32:21 UTC  CROP  P08 P08_c01.jpg scan_box=984,450,1090,518 size=700x449
2026-12-03 08:32:21 UTC  CROP  P16 P16_c01.jpg scan_box=724,1847,892,1901 size=700x225
2026-12-03 08:32:22 UTC  CROP  P15 P15_c01.jpg scan_box=1087,1701,1220,1774 size=700x384 on=G03
2026-12-03 08:32:22 UTC  CROP  P17 P17_c01.jpg scan_box=987,1937,1127,2012 size=700x375 on=G04
2026-12-03 08:33:26 UTC  READINGS  places=3 letters=3 seen_sha256=9ede89fbe659789959b8d07bc5f9f09bbecb9e5d790fce9895428c79bd97823c
2026-12-03 08:35:56 UTC  APPLY  places=3 changed=3 page_sha256=8ab45c9411db7577fab74c5c48066b697b06a8fc9ed987da072c657f6cefdf99 answers_sha256=c5c82391d3a464a6fcf9b5429e64b5b85dec817ad532c0b39207ebb4f6fcaef0 unknown_commands=0
2026-12-03 08:35:56 UTC  DONE  all conditions hold
2026-12-03 08:36:42 UTC  DONE  all conditions hold
```
