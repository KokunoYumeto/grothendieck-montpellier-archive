# How the run worked: Q85_09_85_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_09_85_048

Page: cote 85, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:12 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=22
2026-12-02 11:34:26 UTC  CROP  P01 P01_c01.jpg scan_box=374,31,679,116 size=700x195
2026-12-02 11:34:26 UTC  CROP  P01 P01_c02.jpg scan_box=1062,33,1305,124 size=700x262
2026-12-02 11:34:27 UTC  CROP  P02 P02_c01.jpg scan_box=492,144,771,210 size=700x166
2026-12-02 11:34:27 UTC  CROP  P03 P03_c01.jpg scan_box=559,230,967,323 size=700x160
2026-12-02 11:34:27 UTC  CROP  P04 P04_c01.jpg scan_box=1149,386,1620,566 size=700x268
2026-12-02 11:34:27 UTC  CROP  P05 P05_c01.jpg scan_box=242,775,413,825 size=700x205
2026-12-02 11:34:27 UTC  CROP  P06 P06_c01.jpg scan_box=410,733,781,832 size=700x187
2026-12-02 11:34:27 UTC  CROP  P08 P08_c01.jpg scan_box=1342,760,1634,823 size=700x151
2026-12-02 11:34:27 UTC  CROP  P09 P09_c01.jpg scan_box=509,850,715,917 size=700x228
2026-12-02 11:34:28 UTC  CROP  P10 P10_c01.jpg scan_box=375,955,454,1013 size=700x514
2026-12-02 11:34:28 UTC  CROP  P13 P13_c01.jpg scan_box=246,1003,562,1131 size=700x284
2026-12-02 11:34:28 UTC  CROP  P19 P19_c01.jpg scan_box=743,1668,1182,1770 size=700x163
2026-12-02 11:34:28 UTC  CROP  P19 P19_c02.jpg scan_box=802,1970,1177,2059 size=700x166
2026-12-02 11:34:28 UTC  CROP  P20 P20_c01.jpg scan_box=1367,2028,1556,2110 size=700x304
2026-12-02 11:34:28 UTC  CROP  X01 X01_c01.jpg scan_box=1429,1261,1583,1360 size=700x450 on=G05
2026-12-02 11:36:13 UTC  READINGS  places=12 letters=24 seen_sha256=5cd90bc43f55be202f555d4b53fe94d9f81f909b807a01d29f3c0cb41d98ae14
2026-12-02 11:38:49 UTC  APPLY  places=12 changed=4 page_sha256=784913cc25518454a22fd27f95d97b5d60dd7652afe485364b12a96d8fd906a8 answers_sha256=a132a99b1ff60f8bed24e4f67a238c9d61eeb0f6e419222fe21c4e5290859c66 unknown_commands=0
2026-12-02 11:38:49 UTC  DONE  all conditions hold
2026-12-02 12:07:20 UTC  DONE  all conditions hold
```
