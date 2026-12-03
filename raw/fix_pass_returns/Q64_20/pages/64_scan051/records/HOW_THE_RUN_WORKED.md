# How the run worked: Q64_20_64_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_20_64_051

Page: cote 64, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: P11 (none (G03 x0.85)).

## The log

```
2026-12-03 14:38:51 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=22
2026-12-03 14:40:47 UTC  CROP  P01 P01_c01.jpg scan_box=1474,121,1651,198 size=700x305
2026-12-03 14:40:48 UTC  CROP  P03 P03_c01.jpg scan_box=401,366,491,427 size=700x474
2026-12-03 14:40:48 UTC  CROP  P03 P03_c02.jpg scan_box=358,413,750,479 size=700x118
2026-12-03 14:40:48 UTC  CROP  P05 P05_c01.jpg scan_box=693,525,1125,653 size=700x207
2026-12-03 14:40:48 UTC  CROP  P07 P07_c01.jpg scan_box=215,888,562,1010 size=700x246
2026-12-03 14:40:49 UTC  CROP  P08 P08_c01.jpg scan_box=506,856,1170,977 size=700x128
2026-12-03 14:40:49 UTC  CROP  P09 P09_c01.jpg scan_box=1477,840,1652,942 size=700x408
2026-12-03 14:40:49 UTC  CROP  P13 P13_c01.jpg scan_box=275,1597,462,1677 size=700x299
2026-12-03 14:40:49 UTC  CROP  P16 P16_c01.jpg scan_box=1392,1571,1635,1702 size=700x377
2026-12-03 14:40:49 UTC  CROP  P17 P17_c01.jpg scan_box=259,1791,449,1913 size=700x449
2026-12-03 14:40:49 UTC  CROP  P19 P19_c01.jpg scan_box=640,1975,1008,2068 size=700x177
2026-12-03 14:40:50 UTC  CROP  P21 P21_c01.jpg scan_box=1356,2046,1575,2134 size=700x281
2026-12-03 14:40:50 UTC  CROP  P22 P22_c01.jpg scan_box=1410,2154,1578,2238 size=700x350
2026-12-03 14:42:14 UTC  CROP  P23 P23_c01.jpg scan_box=42,525,214,706 size=665x700 on=M01
2026-12-03 14:42:15 UTC  CROP  P24 P24_c01.jpg scan_box=75,1189,188,1313 size=638x700 on=M01
2026-12-03 14:42:15 UTC  CROP  P24 P24_c02.jpg scan_box=196,981,399,1190 size=680x700 on=M01
2026-12-03 14:43:34 UTC  CROP  P23 P23_c02.jpg scan_box=13,62,344,386 size=700x685 on=M01
2026-12-03 14:43:35 UTC  CROP  P24 P24_c03.jpg scan_box=116,1123,422,1481 size=598x700 on=M01
2026-12-03 14:43:35 UTC  CROP  X01 X01_c01.jpg scan_box=330,493,434,560 size=700x451 on=G02
2026-12-03 14:45:03 UTC  READINGS  places=16 letters=32 seen_sha256=6d90ff627505c1171190c9920eba80ad919c135bf99a4214022355ae969a86ea
2026-12-03 14:49:26 UTC  APPLY  places=16 changed=8 page_sha256=d7e8b481ccd9b38e72cc4a75abeeb6ce5e5b084ef8722cadbf7c29d45559f362 answers_sha256=74d53a73b459cd7c543e4e6ab77f55f56bd9d22b9cebee4916b8ca4b58930cd0 unknown_commands=0
2026-12-03 14:49:26 UTC  DONE  all conditions hold
```
