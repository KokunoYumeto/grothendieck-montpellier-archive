# How the run worked: Q27_03_27_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_03_27_019

Page: cote 27, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:42 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-02 13:03:18 UTC  CROP  P01 P01_c01.jpg scan_box=1109,2020,1446,2107 size=700x181 on=G05
2026-12-02 13:03:18 UTC  CROP  P02 P02_c01.jpg scan_box=15,1965,618,2125 size=700x186 on=page.jpg
2026-12-02 13:03:18 UTC  CROP  P03 P03_c01.jpg scan_box=1186,1865,1429,1930 size=700x187 on=G04
2026-12-02 13:03:19 UTC  CROP  P04 P04_c01.jpg scan_box=351,1850,585,1937 size=700x260 on=G04
2026-12-02 13:03:19 UTC  CROP  P07 P07_c01.jpg scan_box=274,1543,508,1673 size=700x389 on=G03
2026-12-02 13:03:19 UTC  CROP  P09 P09_c01.jpg scan_box=788,1340,1092,1446 size=700x244 on=G03
2026-12-02 13:03:20 UTC  CROP  P10 P10_c01.jpg scan_box=355,1357,549,1440 size=700x299 on=G03
2026-12-02 13:03:21 UTC  CROP  P13 P13_c01.jpg scan_box=1151,1151,1393,1240 size=700x257 on=G02
2026-12-02 13:03:21 UTC  CROP  P15 P15_c01.jpg scan_box=108,1068,368,1168 size=700x269 on=G02
2026-12-02 13:03:21 UTC  CROP  P16 P16_c01.jpg scan_box=1075,839,1389,950 size=700x247 on=G02
2026-12-02 13:03:22 UTC  CROP  P17 P17_c01.jpg scan_box=981,633,1219,756 size=700x362 on=G02
2026-12-02 13:03:22 UTC  CROP  P17 P17_c02.jpg scan_box=636,658,971,768 size=700x230 on=G02
2026-12-02 13:03:22 UTC  CROP  P18 P18_c01.jpg scan_box=705,502,1128,632 size=700x215 on=page.jpg
2026-12-02 13:03:22 UTC  CROP  P18 P18_c02.jpg scan_box=316,487,743,647 size=700x262 on=page.jpg
2026-12-02 13:03:23 UTC  CROP  P18 P18_c03.jpg scan_box=472,376,844,518 size=700x267 on=G01
2026-12-02 13:03:23 UTC  CROP  P19 P19_c01.jpg scan_box=514,239,896,385 size=700x268 on=page.jpg
2026-12-02 13:05:07 UTC  CROP  P19 P19_c02.jpg scan_box=343,224,579,388 size=700x486 on=page.jpg
2026-12-02 13:05:07 UTC  CROP  P12 P12_c01.jpg scan_box=758,1261,1158,1347 size=700x150 on=G03
2026-12-02 13:06:21 UTC  READINGS  places=13 letters=26 seen_sha256=1c5b845d3ea1300230430fb79d32de5667d253beb80b14581b14959979cbb11e
2026-12-02 13:08:46 UTC  CROP  X01 X01_c01.jpg scan_box=832,849,1065,944 size=700x285 on=G02
2026-12-02 13:10:18 UTC  APPLY  places=13 changed=7 page_sha256=2fcc05736a822e64e0bf60e9b62a3f1ecd014508c4ba60062e38493ec424e40d answers_sha256=344f2125f45e5ca2b7e226eb06b031d9979f0c12c64b7af697cc55fdbefc05be unknown_commands=0
2026-12-02 13:10:18 UTC  DONE  all conditions hold
2026-12-02 13:11:56 UTC  DONE  all conditions hold
2026-12-02 13:11:58 UTC  DONE  all conditions hold
```
