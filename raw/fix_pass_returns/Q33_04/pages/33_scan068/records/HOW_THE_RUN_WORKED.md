# How the run worked: Q33_04_33_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_04_33_068

Page: cote 33, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |
| kept, without a close-up | 4 |

Changed without a close-up: P19 (none (G06 x1.00)).

## The log

```
2026-12-02 11:41:49 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=19
2026-12-02 11:43:43 UTC  CROP  P01 P01_c01.jpg scan_box=329,46,721,180 size=700x239
2026-12-02 11:43:44 UTC  CROP  P02 P02_c01.jpg scan_box=601,141,737,256 size=700x592
2026-12-02 11:43:44 UTC  CROP  P02 P02_c02.jpg scan_box=776,137,1086,274 size=700x309
2026-12-02 11:43:44 UTC  CROP  P03 P03_c01.jpg scan_box=399,345,645,450 size=700x299
2026-12-02 11:43:44 UTC  CROP  P10 P10_c01.jpg scan_box=778,769,868,846 size=700x599
2026-12-02 11:43:44 UTC  CROP  P11 P11_c01.jpg scan_box=1167,753,1556,840 size=700x157 on=page.jpg
2026-12-02 11:43:44 UTC  CROP  P12 P12_c01.jpg scan_box=453,866,632,972 size=700x415
2026-12-02 11:43:45 UTC  CROP  P12 P12_c02.jpg scan_box=798,844,1272,971 size=700x188
2026-12-02 11:43:45 UTC  CROP  P13 P13_c01.jpg scan_box=404,1122,711,1229 size=700x244
2026-12-02 11:43:45 UTC  CROP  P13 P13_c02.jpg scan_box=422,1230,820,1354 size=700x218
2026-12-02 11:43:45 UTC  CROP  P13 P13_c03.jpg scan_box=943,1122,1556,1331 size=700x239 on=page.jpg
2026-12-02 11:43:45 UTC  CROP  P14 P14_c01.jpg scan_box=290,1446,777,1588 size=700x204
2026-12-02 11:43:45 UTC  CROP  P14 P14_c02.jpg scan_box=764,1432,1353,1659 size=700x270
2026-12-02 11:43:46 UTC  CROP  P14 P14_c03.jpg scan_box=1355,1344,1710,1549 size=700x404
2026-12-02 11:43:46 UTC  CROP  P18 P18_c01.jpg scan_box=820,2059,1247,2140 size=700x133
2026-12-02 11:43:46 UTC  CROP  P18 P18_c02.jpg scan_box=1247,2054,1647,2134 size=700x140
2026-12-02 11:43:46 UTC  CROP  P17 P17_c01.jpg scan_box=416,1996,745,2083 size=700x185
2026-12-02 11:45:08 UTC  CROP  X01 X01_c01.jpg scan_box=656,342,786,444 size=700x549 on=G01
2026-12-02 11:46:18 UTC  READINGS  places=15 letters=30 seen_sha256=08a687223a7522bd369aafbaf532d89459d2a691806d82fb3428ab45b1dbc9c7
2026-12-02 11:49:56 UTC  APPLY  places=15 changed=8 page_sha256=35e9656a6e56bb5e4948fceb572ecb99ec85b561cdd8cb8d0412ecd4648711ee answers_sha256=e153ae95d7b6169091be639f1d415d109a821ed8953e4df056659f8ebc7ad5fd unknown_commands=0
2026-12-02 11:49:56 UTC  DONE  all conditions hold
2026-12-02 12:10:42 UTC  DONE  all conditions hold
```
