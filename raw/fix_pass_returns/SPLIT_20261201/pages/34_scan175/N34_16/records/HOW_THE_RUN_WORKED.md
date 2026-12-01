# How the run worked: N34_16_34_175

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_16_34_175

Page: cote 34, scan 175. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:41:34 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-01 17:42:24 UTC  CROP  P01 P01_c01.jpg scan_box=645,76,721,141 size=700x599
2026-12-01 17:42:24 UTC  CROP  P02 P02_c01.jpg scan_box=1033,45,1149,95 size=700x302
2026-12-01 17:42:25 UTC  CROP  P10 P10_c01.jpg scan_box=1052,256,1251,333 size=700x271
2026-12-01 17:42:25 UTC  CROP  P10 P10_c02.jpg scan_box=1252,278,1512,347 size=700x186
2026-12-01 17:42:25 UTC  CROP  P11 P11_c01.jpg scan_box=735,400,998,488 size=700x234
2026-12-01 17:42:26 UTC  CROP  P11 P11_c02.jpg scan_box=1067,415,1291,501 size=700x269
2026-12-01 17:42:26 UTC  CROP  P14 P14_c01.jpg scan_box=664,859,825,915 size=700x243
2026-12-01 17:42:26 UTC  CROP  P16 P16_c01.jpg scan_box=477,933,734,1006 size=700x199
2026-12-01 17:42:27 UTC  CROP  P17 P17_c01.jpg scan_box=749,887,1208,948 size=700x93
2026-12-01 17:42:27 UTC  CROP  P17 P17_c02.jpg scan_box=1198,879,1557,947 size=700x133
2026-12-01 17:42:27 UTC  CROP  P23 P23_c01.jpg scan_box=1008,1180,1196,1252 size=700x268
2026-12-01 17:42:28 UTC  CROP  P28 P28_c01.jpg scan_box=320,1550,395,1625 size=700x700
2026-12-01 17:42:28 UTC  CROP  P34 P34_c01.jpg scan_box=734,1762,844,1833 size=700x452
2026-12-01 17:42:29 UTC  CROP  P37 P37_c01.jpg scan_box=628,1894,1061,1979 size=700x137
2026-12-01 17:42:55 UTC  READINGS  places=11 letters=21 seen_sha256=393be58ceb4971de2636552b8eeda3bc2c03d777e1bc0cbf7e8518477da2cedc
2026-12-01 17:43:38 UTC  CROP  P34 P34_c02.jpg scan_box=742,1772,804,1824 size=700x587
2026-12-01 17:45:05 UTC  APPLY  places=11 changed=4 page_sha256=4d56769165eeb0bedcbda9951e943dd2f348941ff7849e67af65f7b75b669b5e answers_sha256=f0babb052f0d26d75447919bcee371dc9c09e502a86fcb2a944894abb125675e unknown_commands=0
2026-12-01 17:45:05 UTC  DONE  all conditions hold
2026-12-01 18:26:20 UTC  DONE  all conditions hold
```
