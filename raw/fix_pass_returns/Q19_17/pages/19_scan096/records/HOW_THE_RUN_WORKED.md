# How the run worked: Q19_17_19_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_17_19_096

Page: cote 19, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:59 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=11
2026-12-02 11:55:33 UTC  CROP  P01 P01_c01.jpg scan_box=617,96,693,172 size=700x700
2026-12-02 11:55:34 UTC  CROP  P02 P02_c01.jpg scan_box=663,371,746,456 size=684x700
2026-12-02 11:55:34 UTC  CROP  P02 P02_c02.jpg scan_box=808,302,939,372 size=700x374
2026-12-02 11:55:34 UTC  CROP  P02 P02_c03.jpg scan_box=816,380,947,460 size=700x427
2026-12-02 11:55:34 UTC  CROP  P03 P03_c01.jpg scan_box=209,415,362,504 size=700x407 on=page.jpg
2026-12-02 11:55:34 UTC  CROP  P04 P04_c01.jpg scan_box=759,472,946,552 size=700x299
2026-12-02 11:55:35 UTC  CROP  P05 P05_c01.jpg scan_box=649,708,782,786 size=700x411
2026-12-02 11:55:35 UTC  CROP  P06 P06_c01.jpg scan_box=1280,668,1369,752 size=700x661
2026-12-02 11:55:35 UTC  CROP  P08 P08_c01.jpg scan_box=499,893,707,998 size=700x353
2026-12-02 11:55:35 UTC  CROP  P09 P09_c01.jpg scan_box=652,977,736,1076 size=594x700
2026-12-02 11:55:36 UTC  CROP  P09 P09_c02.jpg scan_box=792,972,1003,1053 size=700x269
2026-12-02 11:55:36 UTC  CROP  P11 P11_c01.jpg scan_box=693,1245,786,1317 size=700x542
2026-12-02 11:57:08 UTC  READINGS  places=10 letters=20 seen_sha256=8f7117e6529e22376a56678779d86718ac02b1db2c55ce62248e33118c9993a5
2026-12-02 11:58:20 UTC  CROP  P02 P02_c04.jpg scan_box=668,299,765,371 size=700x520
2026-12-02 11:58:20 UTC  CROP  X01 X01_c01.jpg scan_box=1294,1012,1390,1099 size=700x634 on=G03
2026-12-02 11:59:56 UTC  APPLY  places=10 changed=8 page_sha256=23b28aaec033de4a15fad82f22a53ad777e5c6b537ed37ff427ca0447db9a282 answers_sha256=73ee5c75c1ccde7e6a06507a332f24a724bca9610052c71f7d22c911cfb649b8 unknown_commands=0
2026-12-02 11:59:56 UTC  DONE  all conditions hold
2026-12-02 12:01:25 UTC  DONE  all conditions hold
```
