# How the run worked: Q157x5_82_157-5_412

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_82_157-5_412

Page: cote 157-5, scan 412. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:27 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=23
2026-12-03 15:34:36 UTC  CROP  P02 P02_c01.jpg scan_box=646,103,776,186 size=700x447
2026-12-03 15:34:36 UTC  CROP  P02 P02_c02.jpg scan_box=409,78,602,190 size=700x406
2026-12-03 15:34:37 UTC  CROP  P03 P03_c01.jpg scan_box=1285,315,1459,384 size=700x278
2026-12-03 15:34:38 UTC  CROP  P04 P04_c01.jpg scan_box=1029,432,1199,530 size=700x404
2026-12-03 15:34:39 UTC  CROP  P05 P05_c01.jpg scan_box=1147,864,1279,964 size=700x530
2026-12-03 15:34:40 UTC  CROP  P08 P08_c01.jpg scan_box=262,1296,567,1414 size=700x271
2026-12-03 15:34:41 UTC  CROP  P11 P11_c01.jpg scan_box=1122,1254,1253,1347 size=700x497
2026-12-03 15:34:42 UTC  CROP  P16 P16_c01.jpg scan_box=1298,1303,1659,1427 size=700x240
2026-12-03 15:34:43 UTC  CROP  P21 P21_c01.jpg scan_box=1280,1829,1566,1939 size=700x269
2026-12-03 15:34:44 UTC  CROP  P23 P23_c01.jpg scan_box=288,2184,499,2299 size=700x382
2026-12-03 15:35:51 UTC  CROP  P05 P05_c02.jpg scan_box=794,2215,966,2314 size=700x403 on=G04
2026-12-03 15:35:52 UTC  CROP  P11 P11_c02.jpg scan_box=756,1280,861,1373 size=700x620
2026-12-03 15:35:52 UTC  CROP  P23 P23_c02.jpg scan_box=595,820,762,931 size=700x465 on=G03
2026-12-03 15:36:51 UTC  READINGS  places=9 letters=9 seen_sha256=c647e0738e6aba9ab969f42aa650fa37c815c02fd6ba3cf489af3a8418642f55
2026-12-03 15:38:42 UTC  APPLY  places=9 changed=7 page_sha256=e9f28f31f245d07ef815d740a19a9d535e376e96c33237dfca57f96f8ce35354 answers_sha256=6af73a5a498082e56a66d43f7980f89668ccaf5d7cf71e2cd35e701445fb371e unknown_commands=0
2026-12-03 15:38:42 UTC  DONE  all conditions hold
2026-12-03 15:55:39 UTC  APPLY  places=9 changed=7 page_sha256=e9f28f31f245d07ef815d740a19a9d535e376e96c33237dfca57f96f8ce35354 answers_sha256=6af73a5a498082e56a66d43f7980f89668ccaf5d7cf71e2cd35e701445fb371e unknown_commands=0
2026-12-03 15:55:40 UTC  DONE  all conditions hold
2026-12-03 16:06:50 UTC  DONE  all conditions hold
```
