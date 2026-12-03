# How the run worked: Q32_01_32_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_01_32_016

Page: cote 32, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:26 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=8
2026-12-03 15:40:42 UTC  CROP  P01 P01_c01.jpg scan_box=267,7,394,74 size=700x369
2026-12-03 15:40:43 UTC  CROP  P02 P02_c01.jpg scan_box=193,112,309,182 size=700x422
2026-12-03 15:40:43 UTC  CROP  P03 P03_c01.jpg scan_box=44,179,211,248 size=700x289
2026-12-03 15:40:43 UTC  CROP  P04 P04_c01.jpg scan_box=307,177,424,243 size=700x395
2026-12-03 15:40:43 UTC  CROP  P04 P04_c02.jpg scan_box=87,232,368,307 size=700x187
2026-12-03 15:40:44 UTC  CROP  P05 P05_c01.jpg scan_box=75,372,489,566 size=700x328
2026-12-03 15:40:44 UTC  CROP  P06 P06_c01.jpg scan_box=62,723,245,786 size=700x241
2026-12-03 15:40:44 UTC  CROP  P07 P07_c01.jpg scan_box=232,719,417,793 size=700x280
2026-12-03 15:40:44 UTC  CROP  P08 P08_c01.jpg scan_box=212,795,308,859 size=700x467
2026-12-03 15:42:35 UTC  CROP  P10 P10_c01.jpg scan_box=446,174,499,249 size=495x700
2026-12-03 15:42:35 UTC  CROP  P11 P11_c01.jpg scan_box=445,353,500,440 size=443x700
2026-12-03 15:42:35 UTC  CROP  P12 P12_c01.jpg scan_box=16,605,78,676 size=611x700
2026-12-03 15:42:36 UTC  CROP  P14 P14_c01.jpg scan_box=445,709,497,792 size=439x700
2026-12-03 15:43:16 UTC  READINGS  places=12 letters=20 seen_sha256=05d3f24c3fe8323df6334b4cb63ae38c7ebaf475f4325272d6296d988b0f6929
2026-12-03 15:45:32 UTC  CROP  X01 X01_c01.jpg scan_box=184,597,393,662 size=700x218 on=G02
2026-12-03 15:48:53 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 15:49:33 UTC  APPLY  places=12 changed=8 page_sha256=e010440dfdc0671bd25172304e977b4145fc6b526fa75dd924caf19d26c9f5a4 answers_sha256=97da96f8ad7ba5b96a542f33fcdbd2c81877d1f6f4f0af8bf6c9d9605daf5976 unknown_commands=0
2026-12-03 15:49:33 UTC  DONE  all conditions hold
2026-12-03 15:54:48 UTC  DONE  all conditions hold
```
