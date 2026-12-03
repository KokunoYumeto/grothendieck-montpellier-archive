# How the run worked: Q157x3_53_157-3_266

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_53_157-3_266

Page: cote 157-3, scan 266. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:16 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=11
2026-12-03 20:43:25 UTC  CROP  P01 P01_c01.jpg scan_box=526,182,644,285 size=700x611
2026-12-03 20:43:25 UTC  CROP  P02 P02_c01.jpg scan_box=538,545,1098,699 size=700x192
2026-12-03 20:43:25 UTC  CROP  P04 P04_c01.jpg scan_box=604,980,864,1111 size=700x353
2026-12-03 20:43:25 UTC  CROP  P10 P10_c01.jpg scan_box=1005,2030,1190,2151 size=700x458
2026-12-03 20:43:25 UTC  CROP  P11 P11_c01.jpg scan_box=864,2148,1041,2255 size=700x423
2026-12-03 20:43:25 UTC  CROP  X01 X01_c01.jpg scan_box=1380,939,1652,1132 size=700x497 on=G02
2026-12-03 20:43:25 UTC  CROP  X02 X02_c01.jpg scan_box=651,1820,1353,2001 size=700x180 on=G03
2026-12-03 20:43:34 UTC  READINGS  places=5 letters=5 seen_sha256=abe3874fbc181db112fb3e6c35b3f292e78896a3a138a9e5cade633360555fa2
2026-12-03 20:43:50 UTC  APPLY  places=5 changed=5 page_sha256=07c17b6c2954c9bc47ecdef82820adf28bc1dd07afa3299dcbff72f8749bd572 answers_sha256=67bd64da9d632ea71afafc791258ff94c63212be94679c41ebfd62c41c8605ba unknown_commands=0
2026-12-03 20:43:50 UTC  DONE  all conditions hold
2026-12-03 20:44:16 UTC  DONE  all conditions hold
```
