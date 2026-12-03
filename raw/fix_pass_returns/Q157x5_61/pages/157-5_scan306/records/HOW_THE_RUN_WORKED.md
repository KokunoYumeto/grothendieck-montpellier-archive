# How the run worked: Q157x5_61_157-5_306

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_61_157-5_306

Page: cote 157-5, scan 306. Written by tools/done.py from out/progress.log, 2026-12-03 15:13:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P05 (none (G01 x0.84)).

## The log

```
2026-12-03 15:03:51 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=24
2026-12-03 15:05:26 UTC  CROP  P02 P02_c01.jpg scan_box=1599,393,1665,466 size=633x700
2026-12-03 15:05:26 UTC  CROP  P02 P02_c02.jpg scan_box=734,435,911,496 size=700x241
2026-12-03 15:05:27 UTC  CROP  P03 P03_c01.jpg scan_box=693,491,830,546 size=700x281
2026-12-03 15:05:27 UTC  CROP  P06 P06_c01.jpg scan_box=325,747,387,800 size=700x598
2026-12-03 15:05:27 UTC  CROP  P08 P08_c01.jpg scan_box=934,799,1208,910 size=700x284
2026-12-03 15:05:27 UTC  CROP  P08 P08_c02.jpg scan_box=542,801,795,917 size=700x321
2026-12-03 15:05:27 UTC  CROP  P11 P11_c01.jpg scan_box=530,1058,617,1109 size=700x410
2026-12-03 15:05:27 UTC  CROP  P12 P12_c01.jpg scan_box=630,1056,1238,1159 size=700x119
2026-12-03 15:05:28 UTC  CROP  P13 P13_c01.jpg scan_box=312,1154,590,1249 size=700x239
2026-12-03 15:05:28 UTC  CROP  P16 P16_c01.jpg scan_box=1296,1209,1663,1310 size=700x193
2026-12-03 15:05:28 UTC  CROP  P18 P18_c01.jpg scan_box=1112,1510,1391,1643 size=700x334
2026-12-03 15:05:28 UTC  CROP  P20 P20_c01.jpg scan_box=1088,1832,1291,1913 size=700x279
2026-12-03 15:05:28 UTC  CROP  P23 P23_c01.jpg scan_box=1170,2022,1379,2093 size=700x238
2026-12-03 15:05:29 UTC  CROP  P25 P25_c01.jpg scan_box=40,815,641,1354 size=700x628 on=G02
2026-12-03 15:05:29 UTC  CROP  P26 P26_c01.jpg scan_box=27,1717,398,2036 size=700x602
2026-12-03 15:07:41 UTC  READINGS  places=13 letters=13 seen_sha256=9e7f06f2d96370c2d40c017e619d6c94c6462ea2c5796614134e49bc01deabb1
2026-12-03 15:10:19 UTC  CROP  P03 P03_c02.jpg scan_box=1203,414,1450,488 size=700x210
2026-12-03 15:10:19 UTC  CROP  X01 X01_c01.jpg scan_box=437,937,711,1042 size=700x268 on=G02
2026-12-03 15:13:46 UTC  APPLY  places=13 changed=13 page_sha256=6aa912321f0ef9bf1153ac6b18a6d33d3a8017da94db885e35d3f91ba6067e02 answers_sha256=a7be26db2bf0f7849a3187c2a917c3f6ff19ceeb15af86cd09d43e1bc26fa8dc unknown_commands=0
2026-12-03 15:13:46 UTC  DONE  all conditions hold
```
