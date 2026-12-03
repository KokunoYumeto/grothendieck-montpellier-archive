# How the run worked: Q157x5_74_157-5_372

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_74_157-5_372

Page: cote 157-5, scan 372. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:34 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=22
2026-12-03 20:14:47 UTC  CROP  P01 P01_c01.jpg scan_box=675,74,947,172 size=700x252
2026-12-03 20:14:47 UTC  CROP  P04 P04_c01.jpg scan_box=565,175,1036,286 size=700x165
2026-12-03 20:14:47 UTC  CROP  P08 P08_c01.jpg scan_box=403,545,840,672 size=700x203
2026-12-03 20:14:47 UTC  CROP  P10 P10_c01.jpg scan_box=1069,968,1516,1108 size=700x219
2026-12-03 20:14:47 UTC  CROP  P12 P12_c01.jpg scan_box=480,1200,814,1376 size=700x369
2026-12-03 20:14:48 UTC  CROP  P13 P13_c01.jpg scan_box=694,1230,1467,1360 size=700x118
2026-12-03 20:14:48 UTC  CROP  P18 P18_c01.jpg scan_box=403,1833,910,2015 size=700x251
2026-12-03 20:14:48 UTC  CROP  P19 P19_c01.jpg scan_box=1467,1896,1640,2007 size=700x449
2026-12-03 20:14:48 UTC  CROP  P20 P20_c01.jpg scan_box=1464,1903,1647,1998 size=700x363
2026-12-03 20:14:48 UTC  CROP  P20 P20_c02.jpg scan_box=254,2066,807,2224 size=700x200
2026-12-03 20:14:48 UTC  CROP  P20 P20_c03.jpg scan_box=836,1989,1346,2171 size=700x250
2026-12-03 20:14:48 UTC  CROP  P20 P20_c04.jpg scan_box=269,2164,877,2304 size=700x161
2026-12-03 20:15:04 UTC  READINGS  places=9 letters=9 seen_sha256=15d13d2cf90facd43c57a1eeff665890a11eb2ca04cf2824a95666f6003f735d
2026-12-03 20:15:10 UTC  CROP  X01 X01_c01.jpg scan_box=442,317,671,422 size=700x321 on=G01
2026-12-03 20:15:36 UTC  APPLY  places=9 changed=7 page_sha256=4a2fbc4b7f2d0315356fc4478e697c978215d53eb59b4d5f36474bc15a8ccd3a answers_sha256=faacd8e64987aa197abd1047f854baff836bfac0ea01f5fc62cac8e898340d5f unknown_commands=0
2026-12-03 20:15:36 UTC  DONE  all conditions hold
2026-12-03 20:18:41 UTC  DONE  all conditions hold
```
