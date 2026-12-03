# How the run worked: Q157x2_18_157-2_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_18_157-2_089

Page: cote 157-2, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:16 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-03 20:40:28 UTC  CROP  P02 P02_c01.jpg scan_box=1284,77,1517,198 size=700x364
2026-12-03 20:40:28 UTC  CROP  P02 P02_c02.jpg scan_box=580,192,1028,288 size=700x150
2026-12-03 20:40:28 UTC  CROP  P03 P03_c01.jpg scan_box=471,316,732,464 size=700x397
2026-12-03 20:40:29 UTC  CROP  P03 P03_c02.jpg scan_box=826,305,1134,433 size=700x291
2026-12-03 20:40:29 UTC  CROP  P07 P07_c01.jpg scan_box=750,489,1020,613 size=700x321
2026-12-03 20:40:29 UTC  CROP  P10 P10_c01.jpg scan_box=612,994,978,1141 size=700x281
2026-12-03 20:40:29 UTC  CROP  P11 P11_c01.jpg scan_box=411,1255,966,1399 size=700x182
2026-12-03 20:40:29 UTC  CROP  P11 P11_c02.jpg scan_box=986,1203,1629,1352 size=700x162
2026-12-03 20:40:29 UTC  CROP  P15 P15_c01.jpg scan_box=601,1774,1091,1919 size=700x207
2026-12-03 20:40:29 UTC  CROP  P15 P15_c02.jpg scan_box=1114,1713,1671,1882 size=700x212
2026-12-03 20:40:29 UTC  CROP  P17 P17_c01.jpg scan_box=444,2147,895,2299 size=700x236
2026-12-03 20:40:29 UTC  CROP  P18 P18_c01.jpg scan_box=3,1423,570,2025 size=659x700
2026-12-03 20:40:40 UTC  CROP  P18 P18_c02.jpg scan_box=35,1475,474,2013 size=571x700
2026-12-03 20:40:54 UTC  READINGS  places=8 letters=8 seen_sha256=7c90657ec853c4bd7563faced7ff17f0c289f74dec7defd13693a8096356a1ca
2026-12-03 20:41:05 UTC  CROP  X01 X01_c01.jpg scan_box=1012,1605,1336,1736 size=700x283 on=G04
2026-12-03 20:41:43 UTC  APPLY  places=8 changed=7 page_sha256=b6a1801d3a2be83386fdf3760a23af22d9360217bce3e25968da12a1ca99ca4d answers_sha256=c81435c89e983c30251fdd83207c1b534fd81cc7677dd8f167b0bf4f4424ae17 unknown_commands=0
2026-12-03 20:41:43 UTC  DONE  all conditions hold
2026-12-03 20:45:38 UTC  DONE  all conditions hold
```
