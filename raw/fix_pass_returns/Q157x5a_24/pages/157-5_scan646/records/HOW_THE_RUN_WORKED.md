# How the run worked: Q157x5a_24_157-5_646

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_24_157-5_646

Page: cote 157-5, scan 646. Written by tools/done.py from out/progress.log, 2026-12-03 17:10:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:04:24 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=26
2026-12-03 17:05:14 UTC  CROP  P01 P01_c01.jpg scan_box=689,19,773,88 size=700x575
2026-12-03 17:05:15 UTC  CROP  P04 P04_c01.jpg scan_box=374,420,507,489 size=700x363
2026-12-03 17:05:16 UTC  CROP  P05 P05_c01.jpg scan_box=730,375,913,471 size=700x367
2026-12-03 17:05:16 UTC  CROP  P06 P06_c01.jpg scan_box=1370,377,1627,456 size=700x215
2026-12-03 17:05:17 UTC  CROP  P07 P07_c01.jpg scan_box=843,441,1293,524 size=700x129
2026-12-03 17:05:18 UTC  CROP  P07 P07_c02.jpg scan_box=1252,430,1652,512 size=700x144
2026-12-03 17:05:19 UTC  CROP  P08 P08_c01.jpg scan_box=992,504,1065,600 size=532x700
2026-12-03 17:05:20 UTC  CROP  P12 P12_c01.jpg scan_box=295,822,567,911 size=700x229
2026-12-03 17:05:21 UTC  CROP  P24 P24_c01.jpg scan_box=873,1816,1026,1916 size=700x458
2026-12-03 17:06:31 UTC  CROP  P07 P07_c03.jpg scan_box=1099,458,1441,531 size=700x149
2026-12-03 17:06:57 UTC  READINGS  places=8 letters=8 seen_sha256=586e73d7ee895f57a3c5f6c680847f71be507c353c9107577c59411d210b5b5d
2026-12-03 17:08:54 UTC  CROP  X01 X01_c01.jpg scan_box=1126,206,1234,288 size=700x531 on=G01
2026-12-03 17:08:55 UTC  CROP  X02 X02_c01.jpg scan_box=1588,1080,1659,1147 size=700x661 on=G03
2026-12-03 17:10:15 UTC  APPLY  places=8 changed=7 page_sha256=c90c9d8e8e4dfc24510d94416b838d07695e07475ff47f14309ff1af460937f3 answers_sha256=5f6006aa6eabe26348196505dcbfb36b98eec85a04bad7b508cae9ef873b80a6 unknown_commands=0
2026-12-03 17:10:15 UTC  DONE  all conditions hold
```
