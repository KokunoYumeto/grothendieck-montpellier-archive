# How the run worked: Q118_05_118_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_05_118_020

Page: cote 118, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:57 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-02 12:20:54 UTC  CROP  P01 P01_c01.jpg scan_box=250,211,515,439 size=700x602
2026-12-02 12:20:54 UTC  CROP  P01 P01_c02.jpg scan_box=796,196,1422,404 size=700x233
2026-12-02 12:20:55 UTC  CROP  P01 P01_c03.jpg scan_box=1360,242,1702,366 size=700x254
2026-12-02 12:20:55 UTC  CROP  P03 P03_c01.jpg scan_box=755,456,879,531 size=700x423
2026-12-02 12:20:55 UTC  CROP  P04 P04_c01.jpg scan_box=1272,409,1729,578 size=700x259
2026-12-02 12:20:55 UTC  CROP  P07 P07_c01.jpg scan_box=26,906,408,1433 size=507x700
2026-12-02 12:20:55 UTC  CROP  P08 P08_c01.jpg scan_box=597,1002,971,1297 size=700x552
2026-12-02 12:20:56 UTC  CROP  P09 P09_c01.jpg scan_box=1094,863,1505,1279 size=692x700
2026-12-02 12:20:56 UTC  CROP  P10 P10_c01.jpg scan_box=1331,1187,1736,1540 size=700x610
2026-12-02 12:20:56 UTC  CROP  P15 P15_c01.jpg scan_box=1054,1992,1466,2082 size=700x153
2026-12-02 12:20:56 UTC  CROP  P15 P15_c02.jpg scan_box=1063,2060,1608,2158 size=700x126
2026-12-02 12:20:56 UTC  CROP  P15 P15_c03.jpg scan_box=1122,2127,1413,2308 size=700x435
2026-12-02 12:22:48 UTC  READINGS  places=8 letters=16 seen_sha256=f5fb7df4cc9d81320d25898a9cc069837ff1d9f4eb153a71f622c6c823d20997
2026-12-02 12:24:59 UTC  APPLY  places=8 changed=6 page_sha256=a190d9afa1fd97703ab09c88be96aee665bdb212c10a4ad27e8a7d314d0c5353 answers_sha256=f523693af25379b6691aef339020826b91c142d9635a6207c71d4aac85146573 unknown_commands=0
2026-12-02 12:24:59 UTC  DONE  all conditions hold
2026-12-02 12:57:27 UTC  DONE  all conditions hold
```
