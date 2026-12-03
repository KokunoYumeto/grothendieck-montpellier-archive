# How the run worked: Q93_18_93_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_18_93_018

Page: cote 93, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-03 08:29:05 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=3
2026-12-03 08:30:50 UTC  CROP  P02 P02_c01.jpg scan_box=337,835,527,886 size=700x188
2026-12-03 08:30:50 UTC  CROP  P02 P02_c02.jpg scan_box=725,814,883,874 size=700x266
2026-12-03 08:30:51 UTC  CROP  P03 P03_c01.jpg scan_box=47,889,437,991 size=700x183
2026-12-03 08:30:51 UTC  CROP  P03 P03_c02.jpg scan_box=234,991,522,1085 size=700x228
2026-12-03 08:30:51 UTC  CROP  P03 P03_c03.jpg scan_box=534,889,833,941 size=700x122 on=G01
2026-12-03 08:30:51 UTC  CROP  P04 P04_c01.jpg scan_box=815,970,1122,1063 size=700x212 on=G02
2026-12-03 08:30:51 UTC  CROP  P05 P05_c01.jpg scan_box=122,1844,494,1936 size=700x173 on=G02
2026-12-03 08:30:51 UTC  CROP  P05 P05_c02.jpg scan_box=480,1839,1086,1930 size=700x105 on=G02
2026-12-03 08:32:36 UTC  READINGS  places=4 letters=4 seen_sha256=198142daf8e7adec821867911f6358de1354f0ad96055b42a23af4bc0ca92711
2026-12-03 08:36:44 UTC  APPLY  places=4 changed=4 page_sha256=17f6a20428f2c678fea2e8cd0ee8877d85962fa4bec7eb91a88d0b8927e6f543 answers_sha256=35002e33ca99e63a7fc7ca0f4bada1c7ff69d3fccee4b7a778d50254e5f1583f unknown_commands=0
2026-12-03 08:36:44 UTC  DONE  all conditions hold
2026-12-03 08:47:15 UTC  DONE  all conditions hold
```
