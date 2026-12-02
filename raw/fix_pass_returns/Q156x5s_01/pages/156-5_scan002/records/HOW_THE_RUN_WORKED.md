# How the run worked: Q156x5s_01_156-5_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_01_156-5_002

Page: cote 156-5, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:06 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=23
2026-12-02 15:39:19 UTC  CROP  P01 P01_c01.jpg scan_box=926,212,1053,309 size=700x535
2026-12-02 15:39:19 UTC  CROP  P02 P02_c01.jpg scan_box=582,373,773,496 size=700x451
2026-12-02 15:39:19 UTC  CROP  P03 P03_c01.jpg scan_box=564,558,733,707 size=700x617
2026-12-02 15:39:19 UTC  CROP  P04 P04_c01.jpg scan_box=370,933,471,1018 size=700x589
2026-12-02 15:39:20 UTC  CROP  P05 P05_c01.jpg scan_box=961,885,1463,986 size=700x141
2026-12-02 15:39:20 UTC  CROP  P08 P08_c01.jpg scan_box=490,1188,651,1265 size=700x335
2026-12-02 15:39:20 UTC  CROP  P10 P10_c01.jpg scan_box=1513,1399,1655,1471 size=700x355
2026-12-02 15:39:20 UTC  CROP  P11 P11_c01.jpg scan_box=1232,1463,1406,1527 size=700x257
2026-12-02 15:39:20 UTC  CROP  P12 P12_c01.jpg scan_box=588,1519,832,1588 size=700x198
2026-12-02 15:39:20 UTC  CROP  P18 P18_c01.jpg scan_box=1312,1853,1448,1926 size=700x376
2026-12-02 15:39:21 UTC  CROP  P19 P19_c01.jpg scan_box=1462,1857,1548,1922 size=700x529
2026-12-02 15:39:21 UTC  CROP  P22 P22_c01.jpg scan_box=1172,1975,1305,2053 size=700x411
2026-12-02 15:39:21 UTC  CROP  P22 P22_c02.jpg scan_box=586,2001,754,2097 size=700x400
2026-12-02 15:39:21 UTC  CROP  P26 P26_c01.jpg scan_box=15,629,435,1199 size=516x700
2026-12-02 15:39:21 UTC  CROP  P26 P26_c02.jpg scan_box=7,1103,331,1498 size=574x700
2026-12-02 15:41:34 UTC  READINGS  places=13 letters=18 seen_sha256=a8842f7432e40f6b08bc85c9995f58a4daed6fb90131a705563ca89a5e23d02b
2026-12-02 15:44:05 UTC  CROP  P04 P04_c02.jpg scan_box=754,911,941,990 size=700x296
2026-12-02 15:44:05 UTC  CROP  P10 P10_c02.jpg scan_box=561,1390,776,1475 size=700x277
2026-12-02 15:44:05 UTC  CROP  X01 X01_c01.jpg scan_box=1052,1688,1246,1772 size=700x303 on=G04
2026-12-02 15:44:05 UTC  CROP  X02 X02_c01.jpg scan_box=1204,2190,1344,2275 size=700x425 on=G05
2026-12-02 15:46:23 UTC  APPLY  places=13 changed=7 page_sha256=81a19acfed63a5af24cae3806acaa18095af31621d7a211af9cd3cf299337577 answers_sha256=a9079fd073f1aec53589e19d3f7e889af6a789e3828fe19fc2e98c12f6e9ca70 unknown_commands=0
2026-12-02 15:46:23 UTC  DONE  all conditions hold
```
