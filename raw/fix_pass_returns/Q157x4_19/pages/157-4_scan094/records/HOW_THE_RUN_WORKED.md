# How the run worked: Q157x4_19_157-4_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_19_157-4_094

Page: cote 157-4, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:52 UTC.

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
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:33 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=16
2026-12-03 20:11:43 UTC  CROP  P01 P01_c01.jpg scan_box=592,195,1023,300 size=700x171
2026-12-03 20:11:43 UTC  CROP  P04 P04_c01.jpg scan_box=404,688,668,820 size=700x350
2026-12-03 20:11:44 UTC  CROP  P07 P07_c01.jpg scan_box=233,869,1026,1174 size=700x269
2026-12-03 20:11:44 UTC  CROP  P07 P07_c02.jpg scan_box=865,859,1588,1129 size=700x261
2026-12-03 20:11:44 UTC  CROP  P11 P11_c01.jpg scan_box=788,1256,1229,1445 size=700x300
2026-12-03 20:11:44 UTC  CROP  P12 P12_c01.jpg scan_box=1181,1224,1630,1387 size=700x254
2026-12-03 20:11:44 UTC  CROP  P16 P16_c01.jpg scan_box=406,1849,1173,2353 size=700x460
2026-12-03 20:11:44 UTC  CROP  P16 P16_c02.jpg scan_box=945,1849,1642,2293 size=700x446
2026-12-03 20:11:44 UTC  CROP  P17 P17_c01.jpg scan_box=7,1800,447,2339 size=571x700 on=page.jpg
2026-12-03 20:11:58 UTC  READINGS  places=7 letters=7 seen_sha256=b57372ce88c46e8b1c501f35766a89b484c0fd6fd22e9bc3b9b88314231a477e
2026-12-03 20:12:44 UTC  APPLY-STOPPED  rows P16 and P17 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:13:00 UTC  APPLY  places=7 changed=5 page_sha256=446e1313f55aa3b31974cc2c9c427f9db57458c0b48e6c73bda00b6f4c5fb350 answers_sha256=74a5b4bd6a426774553d7791b757855adc629c6c193fb55b23a9b193062558e6 unknown_commands=0
2026-12-03 20:13:00 UTC  DONE  all conditions hold
2026-12-03 20:16:50 UTC  DONE  all conditions hold
2026-12-03 20:17:52 UTC  DONE  all conditions hold
```
