# How the run worked: Q157x2_61_157-2_305

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_61_157-2_305

Page: cote 157-2, scan 305. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:49 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=30
2026-12-03 15:58:56 UTC  CROP  P02 P02_c01.jpg scan_box=238,172,562,242 size=700x151
2026-12-03 15:58:56 UTC  CROP  P04 P04_c01.jpg scan_box=1389,139,1653,248 size=700x289 on=page.jpg
2026-12-03 15:58:57 UTC  CROP  P10 P10_c01.jpg scan_box=540,444,655,509 size=700x396
2026-12-03 15:58:57 UTC  CROP  P12 P12_c01.jpg scan_box=499,496,700,571 size=700x261
2026-12-03 15:58:57 UTC  CROP  P13 P13_c01.jpg scan_box=676,487,936,571 size=700x226
2026-12-03 15:58:57 UTC  CROP  P16 P16_c01.jpg scan_box=576,761,784,884 size=700x414
2026-12-03 15:58:58 UTC  CROP  P18 P18_c01.jpg scan_box=866,992,1418,1130 size=700x175
2026-12-03 15:58:58 UTC  CROP  P26 P26_c01.jpg scan_box=1184,1567,1294,1661 size=700x598
2026-12-03 15:58:59 UTC  CROP  P30 P30_c01.jpg scan_box=513,2137,857,2239 size=700x208
2026-12-03 15:58:59 UTC  CROP  P30 P30_c02.jpg scan_box=817,2114,1027,2192 size=700x260
2026-12-03 15:58:59 UTC  CROP  P30 P30_c03.jpg scan_box=510,2263,865,2347 size=700x166
2026-12-03 15:58:59 UTC  CROP  X01 X01_c01.jpg scan_box=1369,1386,1589,1495 size=700x347 on=G02
2026-12-03 16:00:18 UTC  READINGS  places=9 letters=9 seen_sha256=4579a2c117e411d30ff008cfadd8adbed9e7b332957961e93784941254b74b06
2026-12-03 16:01:58 UTC  CROP  X02 X02_c01.jpg scan_box=714,1465,887,1552 size=700x352 on=G02
2026-12-03 16:03:48 UTC  APPLY  places=9 changed=9 page_sha256=9526a772158aa59288c8c639dd3f8ddcb32f01ac6a1c4d502039bf6f9cb63e91 answers_sha256=e1e23b89dfab0738ec55b8950d4922c3f1eb18ff4a2326463051d6c7da7debea unknown_commands=0
2026-12-03 16:03:48 UTC  DONE  all conditions hold
2026-12-03 16:16:51 UTC  APPLY  places=9 changed=9 page_sha256=9526a772158aa59288c8c639dd3f8ddcb32f01ac6a1c4d502039bf6f9cb63e91 answers_sha256=b305c62d1c4ae3a36b04a68014ab1439822461c22a0378df996c11605eee36d6 unknown_commands=0
2026-12-03 16:16:51 UTC  DONE  all conditions hold
2026-12-03 16:28:08 UTC  DONE  all conditions hold
```
