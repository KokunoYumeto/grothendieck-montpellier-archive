# How the run worked: Q157x1_38_157-1_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_38_157-1_192

Page: cote 157-1, scan 192. Written by tools/done.py from out/progress.log, 2026-12-03 18:41:36 UTC.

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
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:37:38 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=18
2026-12-03 18:38:17 UTC  CROP  P01 P01_c01.jpg scan_box=311,55,710,251 size=700x344 on=page.jpg
2026-12-03 18:38:17 UTC  CROP  P01 P01_c02.jpg scan_box=429,278,670,418 size=700x407
2026-12-03 18:38:18 UTC  CROP  P09 P09_c01.jpg scan_box=663,1524,896,1613 size=700x267
2026-12-03 18:38:18 UTC  CROP  P11 P11_c01.jpg scan_box=709,1950,790,2051 size=561x700
2026-12-03 18:38:18 UTC  CROP  P13 P13_c01.jpg scan_box=1177,1897,1494,2004 size=700x236
2026-12-03 18:38:18 UTC  CROP  P14 P14_c01.jpg scan_box=562,2040,1034,2151 size=700x165
2026-12-03 18:38:18 UTC  CROP  P15 P15_c01.jpg scan_box=572,2132,868,2281 size=700x352
2026-12-03 18:38:19 UTC  CROP  X01 X01_c01.jpg scan_box=743,604,861,687 size=700x492 on=G02
2026-12-03 18:38:55 UTC  CROP  P18 P18_c01.jpg scan_box=1386,2170,1557,2266 size=700x393 on=G04
2026-12-03 18:39:46 UTC  READINGS  places=7 letters=7 seen_sha256=e5dbae27d683007742a831066a41418dc93b3b34f4e0df94deaf8228079e40fe
2026-12-03 18:41:36 UTC  APPLY  places=7 changed=8 page_sha256=c20f7baea50d420ef47fa4359e83c9f8cf7e2843c1165bde4d658913297317ff answers_sha256=2d5484ff719d0741af024aa7c3b8fb78dd7ff3a8f662b18f7789236ab1fc6bec unknown_commands=0
2026-12-03 18:41:36 UTC  DONE  all conditions hold
```
