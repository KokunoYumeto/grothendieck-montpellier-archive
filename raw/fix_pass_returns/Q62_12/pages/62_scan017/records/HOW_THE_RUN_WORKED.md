# How the run worked: Q62_12_62_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_12_62_017

Page: cote 62, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:18 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=24
2026-12-02 12:20:27 UTC  CROP  P01 P01_c01.jpg scan_box=474,79,949,152 size=700x108
2026-12-02 12:20:27 UTC  CROP  P02 P02_c01.jpg scan_box=554,244,636,293 size=700x418
2026-12-02 12:20:27 UTC  CROP  P05 P05_c01.jpg scan_box=991,462,1235,515 size=700x152
2026-12-02 12:20:27 UTC  CROP  P07 P07_c01.jpg scan_box=348,642,978,737 size=700x106
2026-12-02 12:20:28 UTC  CROP  P08 P08_c01.jpg scan_box=342,858,982,955 size=700x106
2026-12-02 12:20:28 UTC  CROP  P10 P10_c01.jpg scan_box=1349,920,1478,968 size=700x260
2026-12-02 12:20:28 UTC  CROP  P11 P11_c01.jpg scan_box=1279,1004,1406,1114 size=700x606
2026-12-02 12:20:28 UTC  CROP  P13 P13_c01.jpg scan_box=1558,1048,1627,1110 size=700x629
2026-12-02 12:20:28 UTC  CROP  P14 P14_c01.jpg scan_box=1091,1166,1318,1222 size=700x173
2026-12-02 12:20:29 UTC  CROP  P15 P15_c01.jpg scan_box=649,1246,749,1317 size=700x497
2026-12-02 12:20:29 UTC  CROP  P16 P16_c01.jpg scan_box=831,1225,1033,1312 size=700x301
2026-12-02 12:20:29 UTC  CROP  P18 P18_c01.jpg scan_box=552,1295,748,1376 size=700x289
2026-12-02 12:20:29 UTC  CROP  P21 P21_c01.jpg scan_box=1428,1563,1515,1638 size=700x603
2026-12-02 12:20:29 UTC  CROP  P22 P22_c01.jpg scan_box=625,1800,854,1918 size=700x361
2026-12-02 12:20:29 UTC  CROP  P22 P22_c02.jpg scan_box=1040,1797,1213,1903 size=700x429
2026-12-02 12:20:30 UTC  CROP  P23 P23_c01.jpg scan_box=1367,1790,1560,1867 size=700x279
2026-12-02 12:20:30 UTC  CROP  P25 P25_c01.jpg scan_box=30,767,353,1061 size=700x637
2026-12-02 12:20:30 UTC  CROP  P25 P25_c02.jpg scan_box=25,1039,333,1374 size=644x700
2026-12-02 12:21:44 UTC  READINGS  places=19 letters=37 seen_sha256=8fdf01f41e2239bd2c9aa2b883f41a409f6ffd266baa7ca1d962c03a05646c10
2026-12-02 12:23:30 UTC  CROP  P05 P05_c02.jpg scan_box=312,501,790,592 size=700x133
2026-12-02 12:24:28 UTC  CROP  P25 P25_c03.jpg scan_box=19,1202,439,1466 size=700x440 on=page.jpg
2026-12-02 12:27:32 UTC  APPLY  places=19 changed=4 page_sha256=b31d5c9abf4c3476a60c4ec3ad28ec93c4e33921149524b5e58e58a37559c4c0 answers_sha256=959d95486b983b5cf2c6a7cae17e74a9b99c79e55d9004b78d2029a44557ecb9 unknown_commands=0
2026-12-02 12:27:32 UTC  DONE  all conditions hold
2026-12-02 13:03:43 UTC  DONE  all conditions hold
```
