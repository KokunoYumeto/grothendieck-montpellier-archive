# How the run worked: Q64_16_64_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_16_64_030

Page: cote 64, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 16:54:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:28:26 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-03 16:29:22 UTC  CROP  P01 P01_c01.jpg scan_box=315,71,615,138 size=700x156
2026-12-03 16:29:23 UTC  CROP  P02 P02_c01.jpg scan_box=561,327,866,464 size=700x314
2026-12-03 16:29:23 UTC  CROP  P02 P02_c02.jpg scan_box=421,446,604,632 size=689x700
2026-12-03 16:29:23 UTC  CROP  P02 P02_c03.jpg scan_box=951,567,1168,677 size=700x355
2026-12-03 16:29:23 UTC  CROP  P03 P03_c01.jpg scan_box=700,975,1257,1082 size=700x134
2026-12-03 16:29:23 UTC  CROP  P10 P10_c01.jpg scan_box=1224,1336,1368,1416 size=700x389
2026-12-03 16:29:23 UTC  CROP  P13 P13_c01.jpg scan_box=330,1554,861,1676 size=700x161
2026-12-03 16:29:24 UTC  CROP  P15 P15_c01.jpg scan_box=816,1745,1123,1808 size=700x144
2026-12-03 16:29:24 UTC  CROP  P16 P16_c01.jpg scan_box=1021,1793,1178,1877 size=700x375
2026-12-03 16:29:24 UTC  CROP  P16 P16_c02.jpg scan_box=1010,1917,1282,2001 size=700x216
2026-12-03 16:29:49 UTC  CROP  X01 X01_c01.jpg scan_box=307,2105,1029,2297 size=700x186 on=page.jpg
2026-12-03 16:30:38 UTC  READINGS  places=7 letters=14 seen_sha256=3ed5021094c35d862c916e740faa92009133fafc08c0e633b72af06ea162c735
2026-12-03 16:32:02 UTC  APPLY  places=7 changed=3 page_sha256=99021a49a9ca3164892d4bf1770402bdf8f3d5918dd27cf6e8bfc6c11e6203ba answers_sha256=076f5ec387c89a210fbc84e104a92b6ede8335d8100d7522895702afe8862bed unknown_commands=0
2026-12-03 16:32:03 UTC  DONE  all conditions hold
2026-12-03 16:54:31 UTC  DONE  all conditions hold
```
