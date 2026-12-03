# How the run worked: Q25_09_25_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_09_25_040

Page: cote 25, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:17:29 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=16
2026-12-03 20:17:41 UTC  CROP  P01 P01_c01.jpg scan_box=1513,0,1677,88 size=700x376 on=page.jpg
2026-12-03 20:17:42 UTC  CROP  P02 P02_c01.jpg scan_box=269,272,467,330 size=700x205
2026-12-03 20:17:42 UTC  CROP  P06 P06_c01.jpg scan_box=439,666,628,767 size=700x374
2026-12-03 20:17:42 UTC  CROP  P07 P07_c01.jpg scan_box=405,757,661,841 size=700x230
2026-12-03 20:17:42 UTC  CROP  P13 P13_c01.jpg scan_box=218,1869,757,1960 size=700x118
2026-12-03 20:17:42 UTC  CROP  P13 P13_c02.jpg scan_box=426,1871,686,1923 size=700x140
2026-12-03 20:17:42 UTC  CROP  P08 P08_c01.jpg scan_box=215,1122,556,1278 size=700x320
2026-12-03 20:17:54 UTC  READINGS  places=5 letters=5 seen_sha256=9fb10a671ab1f6940493026d3bb0dfc5a8be9333124b4cd76d09bf0cd0e56dd8
2026-12-03 20:18:01 UTC  CROP  X01 X01_c01.jpg scan_box=555,1309,1166,1402 size=700x107 on=G05
2026-12-03 20:18:02 UTC  CROP  P12 P12_c01.jpg scan_box=907,1676,1284,1774 size=700x182 on=G06
2026-12-03 20:18:28 UTC  APPLY  places=5 changed=5 page_sha256=0b688414c2428d5f3681ea6f71e0124546e7fb1859eaa784454baf6385ed19be answers_sha256=17cca570f952e64a19b8c7f002cea4f9f9bddb098c2887c2cb6fff68b8eab456 unknown_commands=0
2026-12-03 20:18:28 UTC  DONE  all conditions hold
2026-12-03 20:18:43 UTC  DONE  all conditions hold
```
