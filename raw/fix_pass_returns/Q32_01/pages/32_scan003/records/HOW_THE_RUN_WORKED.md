# How the run worked: Q32_01_32_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_01_32_003

Page: cote 32, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |
| kept, without a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:32 UTC  PLACES  places=16 pictures=2 his=2 placed_by_map=15
2026-12-03 15:23:38 UTC  CROP  P01 P01_c01.jpg scan_box=253,25,328,90 size=700x607
2026-12-03 15:23:39 UTC  CROP  P02 P02_c01.jpg scan_box=183,105,248,159 size=700x582
2026-12-03 15:23:39 UTC  CROP  P06 P06_c01.jpg scan_box=181,206,306,274 size=700x381
2026-12-03 15:23:39 UTC  CROP  P07 P07_c01.jpg scan_box=114,269,189,324 size=700x513
2026-12-03 15:23:40 UTC  CROP  P10 P10_c01.jpg scan_box=268,319,322,374 size=687x700
2026-12-03 15:23:40 UTC  CROP  P11 P11_c01.jpg scan_box=114,381,180,432 size=700x541
2026-12-03 15:23:40 UTC  CROP  P16 P16_c01.jpg scan_box=239,473,291,531 size=628x700
2026-12-03 15:24:59 UTC  READINGS  places=16 letters=31 seen_sha256=a1d2a7ff17f2317e882f4249a059016886cf0b51e7f19509951d795f37a3b7ad
2026-12-03 15:27:09 UTC  APPLY  places=16 changed=4 page_sha256=80b0ae5e9ea5daf41fc17df40a1a065bbd4690a03b2952d98be496e63826b30e answers_sha256=39576594d830a185dd95b9af0b31ad35d723e2e8091f4bde19903dda7729a9c6 unknown_commands=0
2026-12-03 15:27:09 UTC  DONE  all conditions hold
```
