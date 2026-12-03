# How the run worked: Q157x2_37_157-2_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_37_157-2_187

Page: cote 157-2, scan 187. Written by tools/done.py from out/progress.log, 2026-12-03 19:06:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:57:34 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=14
2026-12-03 18:58:39 UTC  CROP  P01 P01_c01.jpg scan_box=645,98,787,170 size=700x355
2026-12-03 18:58:39 UTC  CROP  P02 P02_c01.jpg scan_box=949,72,1173,160 size=700x275
2026-12-03 18:58:39 UTC  CROP  P03 P03_c01.jpg scan_box=1302,234,1444,306 size=700x355
2026-12-03 18:58:39 UTC  CROP  P05 P05_c01.jpg scan_box=716,431,833,518 size=700x521
2026-12-03 18:58:39 UTC  CROP  P11 P11_c01.jpg scan_box=1134,1898,1351,2013 size=700x371
2026-12-03 18:58:40 UTC  CROP  P12 P12_c01.jpg scan_box=1414,1887,1597,2001 size=700x436
2026-12-03 18:58:40 UTC  CROP  P14 P14_c01.jpg scan_box=546,2218,629,2343 size=465x700
2026-12-03 18:58:40 UTC  CROP  P14 P14_c02.jpg scan_box=672,2209,886,2335 size=700x412
2026-12-03 18:58:40 UTC  CROP  P14 P14_c03.jpg scan_box=881,2207,1210,2323 size=700x247
2026-12-03 19:00:26 UTC  READINGS  places=7 letters=7 seen_sha256=8dfe5dd574edd7d8a03620d6aa16404a1efa67b944f653e19a02593f611e2320
2026-12-03 19:02:01 UTC  CROP  X01 X01_c01.jpg scan_box=942,2006,1039,2102 size=700x693 on=G03
2026-12-03 19:05:30 UTC  APPLY  places=7 changed=4 page_sha256=299d4b565b43e9a5c0d0adc380f3fafee6fbcec47a085136adadfcc6e949789a answers_sha256=f00bbf95e91f2fcc3c3c04dd7e15094581e223aeaf933e65160c2c1672be59d0 unknown_commands=0
2026-12-03 19:05:30 UTC  DONE  all conditions hold
2026-12-03 19:06:19 UTC  DONE  all conditions hold
```
