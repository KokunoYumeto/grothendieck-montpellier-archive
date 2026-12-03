# How the run worked: Q157x3_04_157-3_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_04_157-3_021

Page: cote 157-3, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:32 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=22
2026-12-03 15:53:43 UTC  CROP  P01 P01_c01.jpg scan_box=529,252,720,315 size=700x231
2026-12-03 15:53:43 UTC  CROP  P04 P04_c01.jpg scan_box=728,271,918,355 size=700x309
2026-12-03 15:53:44 UTC  CROP  P08 P08_c01.jpg scan_box=586,669,1178,807 size=700x163
2026-12-03 15:53:44 UTC  CROP  P13 P13_c01.jpg scan_box=1434,1171,1593,1252 size=700x357
2026-12-03 15:53:44 UTC  CROP  P14 P14_c01.jpg scan_box=624,1397,868,1496 size=700x284
2026-12-03 15:53:44 UTC  CROP  P16 P16_c01.jpg scan_box=530,1576,1077,1677 size=700x129
2026-12-03 15:53:45 UTC  CROP  P17 P17_c01.jpg scan_box=757,1697,990,1790 size=700x279
2026-12-03 15:53:45 UTC  CROP  P18 P18_c01.jpg scan_box=515,1798,762,1942 size=700x408
2026-12-03 15:53:45 UTC  CROP  P18 P18_c02.jpg scan_box=861,1792,959,1924 size=520x700
2026-12-03 15:53:45 UTC  CROP  P21 P21_c01.jpg scan_box=1379,1696,1673,1803 size=700x255
2026-12-03 15:53:46 UTC  CROP  P22 P22_c01.jpg scan_box=534,2228,784,2317 size=700x249
2026-12-03 15:53:46 UTC  CROP  P22 P22_c02.jpg scan_box=877,2210,999,2284 size=700x425
2026-12-03 15:53:46 UTC  CROP  P23 P23_c01.jpg scan_box=18,191,308,460 size=700x649 on=G01
2026-12-03 15:54:51 UTC  CROP  P21 P21_c02.jpg scan_box=1009,2073,1325,2170 size=700x215 on=G05
2026-12-03 15:55:26 UTC  READINGS  places=11 letters=11 seen_sha256=6f767b6b035758e65138166c54a0705781d549d4ced3a22bdb1872904e361d42
2026-12-03 15:58:17 UTC  APPLY  places=11 changed=6 page_sha256=f1e3abe8bdc4809ddcbfd3e1df06b753f553bc26d7a05f8785a0568b89f7bd2c answers_sha256=bbc48a54fab625035cabd5f16c91932520e9612e0a50aff27658d3584588b2e4 unknown_commands=0
2026-12-03 15:58:17 UTC  DONE  all conditions hold
```
