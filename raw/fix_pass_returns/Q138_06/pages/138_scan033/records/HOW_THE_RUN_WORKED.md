# How the run worked: Q138_06_138_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_06_138_033

Page: cote 138, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:23 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 11:48:31 UTC  CROP  P01 P01_c01.jpg scan_box=377,156,712,256 size=700x209
2026-12-02 11:48:31 UTC  CROP  P02 P02_c01.jpg scan_box=420,335,749,461 size=700x268
2026-12-02 11:48:32 UTC  CROP  P03 P03_c01.jpg scan_box=460,561,667,685 size=700x419
2026-12-02 11:48:32 UTC  CROP  P03 P03_c02.jpg scan_box=706,567,1041,669 size=700x213
2026-12-02 11:48:32 UTC  CROP  P04 P04_c01.jpg scan_box=581,826,792,942 size=700x385
2026-12-02 11:48:32 UTC  CROP  P04 P04_c02.jpg scan_box=987,810,1262,941 size=700x333
2026-12-02 11:48:32 UTC  CROP  P04 P04_c03.jpg scan_box=614,968,840,1222 size=623x700
2026-12-02 11:48:33 UTC  CROP  P04 P04_c04.jpg scan_box=1110,953,1321,1209 size=577x700
2026-12-02 11:48:33 UTC  CROP  P05 P05_c01.jpg scan_box=820,1569,1040,1671 size=700x325
2026-12-02 11:48:33 UTC  CROP  P05 P05_c02.jpg scan_box=1087,1584,1429,1677 size=700x190
2026-12-02 11:48:33 UTC  CROP  P06 P06_c01.jpg scan_box=839,1719,909,1828 size=450x700
2026-12-02 11:48:33 UTC  CROP  P07 P07_c01.jpg scan_box=1027,1720,1095,1835 size=414x700
2026-12-02 11:48:34 UTC  CROP  P08 P08_c01.jpg scan_box=295,1867,418,1927 size=700x341
2026-12-02 11:48:34 UTC  CROP  P09 P09_c01.jpg scan_box=595,1830,921,1909 size=700x170
2026-12-02 11:48:34 UTC  CROP  P10 P10_c01.jpg scan_box=1277,1800,1364,1884 size=700x676
2026-12-02 11:48:34 UTC  CROP  P13 P13_c01.jpg scan_box=593,2277,787,2346 size=700x249
2026-12-02 11:48:34 UTC  CROP  P13 P13_c02.jpg scan_box=545,2182,856,2290 size=700x243
2026-12-02 11:48:34 UTC  CROP  P13 P13_c03.jpg scan_box=855,2169,1187,2265 size=700x202
2026-12-02 11:49:10 UTC  CROP  P08 P08_c02.jpg scan_box=1097,1583,1668,1712 size=700x158 on=page.jpg
2026-12-02 11:49:54 UTC  READINGS  places=12 letters=24 seen_sha256=66d3854454a455e09665fa89b0a7e1213c34c10bf45cad97030eb78adaafb76d
2026-12-02 11:52:25 UTC  APPLY  places=12 changed=7 page_sha256=9e4e7eba2fced3b666b13bffe053af41a99e70daed78fc669e104b8cf251d513 answers_sha256=6850f127a056eb08f8a75f7c768306dfea6ab629514524f4a5420c47ad9df7cd unknown_commands=0
2026-12-02 11:52:26 UTC  DONE  all conditions hold
2026-12-02 12:11:53 UTC  DONE  all conditions hold
```
