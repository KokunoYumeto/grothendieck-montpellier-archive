# How the run worked: Q157x5_10_157-5_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_10_157-5_049

Page: cote 157-5, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:45 UTC.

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
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:39 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=24
2026-12-03 15:22:08 UTC  CROP  P02 P02_c01.jpg scan_box=577,419,670,495 size=700x572
2026-12-03 15:22:08 UTC  CROP  P06 P06_c01.jpg scan_box=667,549,777,634 size=700x541
2026-12-03 15:22:08 UTC  CROP  P07 P07_c01.jpg scan_box=867,543,1122,635 size=700x253
2026-12-03 15:22:09 UTC  CROP  P08 P08_c01.jpg scan_box=1057,636,1285,719 size=700x255
2026-12-03 15:22:09 UTC  CROP  P11 P11_c01.jpg scan_box=1563,717,1668,830 size=650x700
2026-12-03 15:22:09 UTC  CROP  P22 P22_c01.jpg scan_box=467,1779,625,1881 size=700x452
2026-12-03 15:22:09 UTC  CROP  P24 P24_c01.jpg scan_box=980,1900,1384,2029 size=700x224
2026-12-03 15:22:09 UTC  CROP  X01 X01_c01.jpg scan_box=740,1344,920,1408 size=700x249 on=G03
2026-12-03 15:22:42 UTC  CROP  P02 P02_c02.jpg scan_box=538,420,628,487 size=700x521
2026-12-03 15:23:32 UTC  READINGS  places=7 letters=7 seen_sha256=a6bc024ea008b8b53ec0fe7f4811b0e41d4bcb651b3553d5d40d6fa9c5fad6ce
2026-12-03 15:26:45 UTC  APPLY  places=7 changed=6 page_sha256=c69609c1c7fbb6d2976f10a19610bf3f374c4513263fb39deb4fec58778382c1 answers_sha256=8910573c30f14d81f74216c58948d2e9b30958af8bfc79506f66a8012686d5d1 unknown_commands=0
2026-12-03 15:26:45 UTC  DONE  all conditions hold
```
