# How the run worked: Q157x5_77_157-5_389

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_77_157-5_389

Page: cote 157-5, scan 389. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:29 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=23
2026-12-03 20:16:45 UTC  CROP  P01 P01_c01.jpg scan_box=1365,102,1534,188 size=700x356
2026-12-03 20:16:45 UTC  CROP  P03 P03_c01.jpg scan_box=1284,176,1503,291 size=700x368
2026-12-03 20:16:45 UTC  CROP  P04 P04_c01.jpg scan_box=504,300,770,434 size=700x353
2026-12-03 20:16:45 UTC  CROP  P06 P06_c01.jpg scan_box=1236,471,1452,590 size=700x386
2026-12-03 20:16:45 UTC  CROP  P08 P08_c01.jpg scan_box=783,678,1047,825 size=700x390
2026-12-03 20:16:45 UTC  CROP  P14 P14_c01.jpg scan_box=172,1386,616,1545 size=700x251
2026-12-03 20:16:45 UTC  CROP  P20 P20_c01.jpg scan_box=1060,1909,1338,2065 size=700x393
2026-12-03 20:16:45 UTC  CROP  P23 P23_c01.jpg scan_box=778,2226,1290,2332 size=700x145
2026-12-03 20:16:45 UTC  CROP  P25 P25_c01.jpg scan_box=15,650,383,1264 size=420x700 on=page.jpg
2026-12-03 20:16:59 UTC  READINGS  places=7 letters=7 seen_sha256=d3380114b7e31e374d3901492df4e72396f38fa74b8e73a1d6aba1d6ef461893
2026-12-03 20:17:51 UTC  APPLY  places=7 changed=7 page_sha256=3f4470bf487ea0768e77f29e6dfb11c13e761a8baa0a6d0232fb5d5ffa900cce answers_sha256=0f1407cd9c55cbb8206bc2d20cd28e041d2779ecb68d19b15bf192b1033ab773 unknown_commands=0
2026-12-03 20:17:51 UTC  DONE  all conditions hold
2026-12-03 20:18:02 UTC  DONE  all conditions hold
```
