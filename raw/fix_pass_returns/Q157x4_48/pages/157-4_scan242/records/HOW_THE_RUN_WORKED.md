# How the run worked: Q157x4_48_157-4_242

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_48_157-4_242

Page: cote 157-4, scan 242. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:17 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=21
2026-12-03 15:34:23 UTC  CROP  P01 P01_c01.jpg scan_box=614,100,837,198 size=700x308
2026-12-03 15:34:23 UTC  CROP  P02 P02_c01.jpg scan_box=325,343,417,443 size=644x700
2026-12-03 15:34:23 UTC  CROP  P03 P03_c01.jpg scan_box=927,310,1257,415 size=700x223
2026-12-03 15:34:23 UTC  CROP  P05 P05_c01.jpg scan_box=998,513,1063,571 size=700x625
2026-12-03 15:34:23 UTC  CROP  P06 P06_c01.jpg scan_box=996,569,1063,632 size=700x658
2026-12-03 15:34:24 UTC  CROP  P07 P07_c01.jpg scan_box=227,698,429,789 size=700x315
2026-12-03 15:34:24 UTC  CROP  P08 P08_c01.jpg scan_box=316,767,478,851 size=700x363
2026-12-03 15:34:24 UTC  CROP  P09 P09_c01.jpg scan_box=336,883,444,980 size=700x629
2026-12-03 15:34:25 UTC  CROP  P10 P10_c01.jpg scan_box=340,1090,449,1190 size=700x642
2026-12-03 15:34:25 UTC  CROP  P11 P11_c01.jpg scan_box=759,1010,1238,1159 size=700x218
2026-12-03 15:34:25 UTC  CROP  P12 P12_c01.jpg scan_box=1418,1010,1592,1105 size=700x382
2026-12-03 15:34:25 UTC  CROP  P16 P16_c01.jpg scan_box=356,1513,505,1628 size=700x540
2026-12-03 15:34:26 UTC  CROP  P18 P18_c01.jpg scan_box=499,1680,612,1789 size=700x675
2026-12-03 15:34:26 UTC  CROP  P19 P19_c01.jpg scan_box=951,1604,1322,1709 size=700x198
2026-12-03 15:34:26 UTC  CROP  P21 P21_c01.jpg scan_box=1116,1769,1229,1898 size=613x700
2026-12-03 15:34:27 UTC  CROP  P22 P22_c01.jpg scan_box=614,1930,879,2048 size=700x312 on=G03
2026-12-03 15:34:27 UTC  CROP  P23 P23_c01.jpg scan_box=571,2115,1134,2250 size=700x168
2026-12-03 15:36:16 UTC  CROP  P05 P05_c02.jpg scan_box=991,546,1069,591 size=700x404
2026-12-03 15:36:55 UTC  READINGS  places=17 letters=17 seen_sha256=2a5a2d706e52080b8f08cc6afe418fdf07841b73c41e3119c4a696d5d9defad8
2026-12-03 15:39:44 UTC  CROP  P22 P22_c02.jpg scan_box=631,1943,717,1990 size=700x383 on=G03
2026-12-03 15:41:21 UTC  APPLY  places=17 changed=16 page_sha256=06547958de929bafdcf2d451e63823870efe497fd81bfd7ab6a2f875acb4e246 answers_sha256=8c123eb5624b9b13dd63a770e960642b30a744a1274edc6a4dab5020a01bfefe unknown_commands=0
2026-12-03 15:41:21 UTC  DONE  all conditions hold
2026-12-03 16:02:58 UTC  DONE  all conditions hold
```
