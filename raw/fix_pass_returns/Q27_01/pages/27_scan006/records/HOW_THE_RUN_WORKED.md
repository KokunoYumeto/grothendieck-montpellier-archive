# How the run worked: Q27_01_27_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_01_27_006

Page: cote 27, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:35 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=21
2026-12-02 08:39:37 UTC  CROP  P02 P02_c01.jpg scan_box=1523,313,1635,379 size=700x412
2026-12-02 08:39:38 UTC  CROP  P03 P03_c01.jpg scan_box=300,815,374,875 size=700x568
2026-12-02 08:39:38 UTC  CROP  P04 P04_c01.jpg scan_box=482,881,627,953 size=700x348
2026-12-02 08:39:38 UTC  CROP  P05 P05_c01.jpg scan_box=775,938,1334,1008 size=700x88
2026-12-02 08:39:38 UTC  CROP  P06 P06_c01.jpg scan_box=622,1007,809,1070 size=700x236
2026-12-02 08:39:38 UTC  CROP  P07 P07_c01.jpg scan_box=1187,1009,1251,1076 size=669x700
2026-12-02 08:39:38 UTC  CROP  P08 P08_c01.jpg scan_box=476,1078,544,1149 size=670x700
2026-12-02 08:39:39 UTC  CROP  P09 P09_c01.jpg scan_box=860,1084,1238,1146 size=700x115
2026-12-02 08:39:39 UTC  CROP  P10 P10_c01.jpg scan_box=725,1150,993,1208 size=700x151
2026-12-02 08:39:39 UTC  CROP  P11 P11_c01.jpg scan_box=241,1207,465,1283 size=700x238
2026-12-02 08:39:39 UTC  CROP  P13 P13_c01.jpg scan_box=1581,1228,1661,1284 size=700x490
2026-12-02 08:39:39 UTC  CROP  P15 P15_c01.jpg scan_box=1057,1456,1149,1509 size=700x403
2026-12-02 08:39:39 UTC  CROP  P16 P16_c01.jpg scan_box=928,1405,1441,1505 size=700x136
2026-12-02 08:39:40 UTC  CROP  P19 P19_c01.jpg scan_box=792,1736,929,1797 size=700x312
2026-12-02 08:39:40 UTC  CROP  P14 P14_c01.jpg scan_box=735,1296,918,1356 size=700x230
2026-12-02 08:39:40 UTC  CROP  P10 P10_c02.jpg scan_box=849,1151,938,1205 size=700x425
2026-12-02 08:41:12 UTC  READINGS  places=14 letters=28 seen_sha256=e412a19e5b87559474829ec5085923c6dd7dd636634b2784bf36914e526f702c
2026-12-02 08:43:06 UTC  APPLY  places=14 changed=5 page_sha256=6960affd755d85811fb8c6dc767a864a94808ce11cdebae254e51d3bca603f0a answers_sha256=407e3c9eba5cace10aa1a68791c08ae99628d5dead1cfe84536583cbf6ae9fb7 unknown_commands=0
2026-12-02 08:43:06 UTC  DONE  all conditions hold
2026-12-02 08:57:40 UTC  APPLY  places=14 changed=5 page_sha256=6960affd755d85811fb8c6dc767a864a94808ce11cdebae254e51d3bca603f0a answers_sha256=10a10c78c49153c9e209e7f1c78a05b2233ae35d0e8f5a64dd39123818b0f302 unknown_commands=0
2026-12-02 08:57:40 UTC  DONE  all conditions hold
2026-12-02 09:04:36 UTC  DONE  all conditions hold
```
