# How the run worked: Q27_03_27_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_03_27_018

Page: cote 27, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:41 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=6
2026-12-02 12:53:45 UTC  CROP  P02 P02_c01.jpg scan_box=163,237,451,418 size=700x440
2026-12-02 12:53:45 UTC  CROP  P02 P02_c02.jpg scan_box=724,437,1237,752 size=700x430
2026-12-02 12:53:45 UTC  CROP  P03 P03_c01.jpg scan_box=746,936,1270,1031 size=700x127
2026-12-02 12:53:46 UTC  CROP  P03 P03_c02.jpg scan_box=553,1293,1061,1449 size=700x215 on=page.jpg
2026-12-02 12:53:46 UTC  CROP  P04 P04_c01.jpg scan_box=856,1468,1083,1638 size=700x524
2026-12-02 12:53:46 UTC  CROP  P05 P05_c01.jpg scan_box=258,1689,383,1779 size=700x504
2026-12-02 12:53:46 UTC  CROP  P06 P06_c01.jpg scan_box=548,1824,701,1953 size=700x590
2026-12-02 12:53:47 UTC  CROP  P09 P09_c01.jpg scan_box=128,1035,584,1339 size=700x467 on=page.jpg
2026-12-02 12:53:47 UTC  CROP  P10 P10_c01.jpg scan_box=1174,1335,1368,1449 size=700x411 on=page.jpg
2026-12-02 12:55:02 UTC  CROP  P02 P02_c03.jpg scan_box=475,162,985,259 size=700x133
2026-12-02 12:55:44 UTC  CROP  P02 P02_c04.jpg scan_box=750,615,1000,700 size=700x238
2026-12-02 12:56:37 UTC  READINGS  places=7 letters=13 seen_sha256=af6eee3c924bea0909985990e3d234c466096a2775d5eeda8324594d524ae10c
2026-12-02 12:59:41 UTC  APPLY  places=7 changed=5 page_sha256=6f5f43a38366dc42c911fa0d306372010ae65cb07a224f41476664fa27b0c190 answers_sha256=4327b6a3f9caa6a7e271c190d9954ab377166f59b4b7c5a341c4ccb66a966382 unknown_commands=0
2026-12-02 12:59:41 UTC  DONE  all conditions hold
2026-12-02 13:11:58 UTC  DONE  all conditions hold
```
