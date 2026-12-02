# How the run worked: Q23_07_23_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_07_23_056

Page: cote 23, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 13:49:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:14 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=16
2026-12-02 13:20:36 UTC  CROP  P02 P02_c01.jpg scan_box=1173,423,1296,498 size=700x427
2026-12-02 13:20:36 UTC  CROP  P03 P03_c01.jpg scan_box=371,538,488,608 size=700x419
2026-12-02 13:20:36 UTC  CROP  P05 P05_c01.jpg scan_box=644,575,706,643 size=638x700
2026-12-02 13:20:36 UTC  CROP  P06 P06_c01.jpg scan_box=1034,665,1139,720 size=700x367
2026-12-02 13:20:36 UTC  CROP  P07 P07_c01.jpg scan_box=886,771,942,836 size=603x700
2026-12-02 13:20:37 UTC  CROP  P09 P09_c01.jpg scan_box=1154,828,1204,882 size=648x700
2026-12-02 13:20:37 UTC  CROP  P12 P12_c01.jpg scan_box=483,1857,568,1907 size=700x412
2026-12-02 13:20:37 UTC  CROP  P13 P13_c01.jpg scan_box=868,1899,930,1950 size=700x576
2026-12-02 13:20:37 UTC  CROP  P14 P14_c01.jpg scan_box=102,1949,450,2043 size=700x189
2026-12-02 13:20:37 UTC  CROP  P15 P15_c01.jpg scan_box=951,1962,1014,2004 size=700x467
2026-12-02 13:20:37 UTC  CROP  P16 P16_c01.jpg scan_box=922,1996,1162,2055 size=700x172
2026-12-02 13:21:19 UTC  READINGS  places=11 letters=22 seen_sha256=c7b742c129d2f0b57b05b4c13d587cc2a1cc659cac09a41486955f506669b1cf
2026-12-02 13:23:40 UTC  CROP  P10 P10_c01.jpg scan_box=1041,944,1098,985 size=700x504
2026-12-02 13:23:41 UTC  CROP  X01 X01_c01.jpg scan_box=410,994,617,1047 size=700x179 on=G03
2026-12-02 13:23:41 UTC  CROP  X02 X02_c01.jpg scan_box=546,1551,1239,1813 size=700x265 on=page.jpg
2026-12-02 13:25:41 UTC  APPLY  places=11 changed=2 page_sha256=287ffa1eb100f7d0def5e6e6ab3f74034eb5436fa2c8706556d0976850034d97 answers_sha256=ff1eeb456c0b8f1d3e634798caf087eab6d8e41299178eeb894e5686cf46cf50 unknown_commands=0
2026-12-02 13:25:41 UTC  DONE  all conditions hold
2026-12-02 13:49:20 UTC  DONE  all conditions hold
```
