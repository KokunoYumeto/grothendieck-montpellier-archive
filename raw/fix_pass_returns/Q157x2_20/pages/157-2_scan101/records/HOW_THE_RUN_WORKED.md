# How the run worked: Q157x2_20_157-2_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_20_157-2_101

Page: cote 157-2, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:37 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 15:39:28 UTC  CROP  P01 P01_c01.jpg scan_box=249,99,335,164 size=700x529
2026-12-03 15:39:29 UTC  CROP  P02 P02_c01.jpg scan_box=615,105,730,168 size=700x383
2026-12-03 15:39:29 UTC  CROP  P04 P04_c01.jpg scan_box=343,472,717,542 size=700x131
2026-12-03 15:39:30 UTC  CROP  P09 P09_c01.jpg scan_box=191,892,618,992 size=700x164 on=page.jpg
2026-12-03 15:39:31 UTC  CROP  P13 P13_c01.jpg scan_box=226,1874,525,1969 size=700x222
2026-12-03 15:39:31 UTC  CROP  P14 P14_c01.jpg scan_box=3,573,255,924 size=503x700 on=page.jpg
2026-12-03 15:39:32 UTC  CROP  P14 P14_c02.jpg scan_box=3,796,315,1179 size=570x700 on=page.jpg
2026-12-03 15:40:52 UTC  CROP  P14 P14_c03.jpg scan_box=187,848,319,1008 size=578x700 on=page.jpg
2026-12-03 15:41:29 UTC  READINGS  places=6 letters=6 seen_sha256=b279963b5a72769b6c2eec02ccf7de99771acf684953307792ffe6b7a27d4751
2026-12-03 15:42:42 UTC  APPLY  places=6 changed=6 page_sha256=d849137beabfb6578e8eca0eaee2a9671d96750d45a92e59d7ae5f4587c0cdb6 answers_sha256=054ddf61d171aa502cf08419a66160928f83910eb2f52d033faf24d8b029b51e unknown_commands=0
2026-12-03 15:42:42 UTC  DONE  all conditions hold
2026-12-03 15:49:38 UTC  DONE  all conditions hold
```
