# How the run worked: Q35_01_35_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q35_01_35_006

Page: cote 35, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 20:41:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:37:21 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=4
2026-12-03 20:37:45 UTC  CROP  P02 P02_c01.jpg scan_box=616,9,870,87 size=700x215
2026-12-03 20:37:45 UTC  CROP  P02 P02_c02.jpg scan_box=29,25,493,457 size=700x652
2026-12-03 20:37:45 UTC  CROP  P02 P02_c03.jpg scan_box=541,283,1035,787 size=686x700
2026-12-03 20:37:45 UTC  CROP  P04 P04_c01.jpg scan_box=600,980,1120,1221 size=700x324
2026-12-03 20:37:45 UTC  CROP  P04 P04_c02.jpg scan_box=397,1359,871,1645 size=700x422
2026-12-03 20:37:45 UTC  CROP  P04 P04_c03.jpg scan_box=1027,1438,1476,1664 size=700x352
2026-12-03 20:37:45 UTC  CROP  P05 P05_c01.jpg scan_box=15,978,350,1625 size=362x700
2026-12-03 20:37:45 UTC  CROP  P06 P06_c01.jpg scan_box=28,807,347,1291 size=461x700
2026-12-03 20:37:45 UTC  CROP  P07 P07_c01.jpg scan_box=1062,817,1410,1064 size=700x497
2026-12-03 20:38:06 UTC  CROP  P05 P05_c02.jpg scan_box=138,1038,303,1480 size=261x700
2026-12-03 20:38:37 UTC  READINGS  places=7 letters=13 seen_sha256=57c12e493f80fe711a9985b144d0f24936da1732f038f009801c6f1197991ca4
2026-12-03 20:40:38 UTC  APPLY-STOPPED  rows P04 and P05 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:41:05 UTC  APPLY  places=7 changed=4 page_sha256=d9950b574bb1753ba8e458a33f02f8af46393aff3e755b710af97946bb6165ee answers_sha256=af5a307b8b9e41d9e80e861f8670e0e86b41649619fb2344a81000565602fb94 unknown_commands=3
2026-12-03 20:41:31 UTC  DONE  all conditions hold
2026-12-03 20:41:42 UTC  DONE  all conditions hold
```
