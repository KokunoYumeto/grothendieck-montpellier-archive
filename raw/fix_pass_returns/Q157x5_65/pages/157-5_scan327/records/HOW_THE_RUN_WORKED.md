# How the run worked: Q157x5_65_157-5_327

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_65_157-5_327

Page: cote 157-5, scan 327. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:09 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=17
2026-12-03 15:33:53 UTC  CROP  P01 P01_c01.jpg scan_box=458,550,699,686 size=700x395
2026-12-03 15:33:54 UTC  CROP  P03 P03_c01.jpg scan_box=863,857,1041,964 size=700x421
2026-12-03 15:33:54 UTC  CROP  P07 P07_c01.jpg scan_box=1161,947,1262,1014 size=700x464
2026-12-03 15:33:54 UTC  CROP  P09 P09_c01.jpg scan_box=562,1068,1041,1159 size=700x133
2026-12-03 15:33:54 UTC  CROP  P10 P10_c01.jpg scan_box=499,1255,689,1377 size=700x449
2026-12-03 15:33:55 UTC  CROP  P10 P10_c02.jpg scan_box=703,1216,1015,1357 size=700x316
2026-12-03 15:33:55 UTC  CROP  P12 P12_c01.jpg scan_box=655,1430,772,1565 size=607x700
2026-12-03 15:33:55 UTC  CROP  P14 P14_c01.jpg scan_box=644,1730,778,1842 size=700x585
2026-12-03 15:33:55 UTC  CROP  P15 P15_c01.jpg scan_box=393,1911,484,1999 size=700x677
2026-12-03 15:33:56 UTC  CROP  P17 P17_c01.jpg scan_box=620,2174,921,2237 size=700x147
2026-12-03 15:35:24 UTC  READINGS  places=9 letters=9 seen_sha256=f4d735799bca32adc69609ec7e5ce776303dd0f4033e15ec865bf0b2c93ef9a3
2026-12-03 15:35:55 UTC  CROP  P14 P14_c02.jpg scan_box=198,1794,355,1861 size=700x299
2026-12-03 15:35:55 UTC  CROP  P17 P17_c02.jpg scan_box=1072,1872,1370,1937 size=700x153 on=G03
2026-12-03 15:37:02 UTC  APPLY  places=9 changed=7 page_sha256=fab1a27193257863937ce70077bed5e1bb415ee35501ddd52c973c4d4aaf3f89 answers_sha256=03069bca4319a3b01587a910bb4eedee4914ed87919faf66dda74dd9bc54f2ca unknown_commands=0
2026-12-03 15:37:02 UTC  DONE  all conditions hold
2026-12-03 15:46:58 UTC  DONE  all conditions hold
```
