# How the run worked: Q157x3_07_157-3_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_07_157-3_032

Page: cote 157-3, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 18:16:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:52 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=16
2026-12-03 18:11:47 UTC  CROP  P03 P03_c01.jpg scan_box=1186,75,1368,162 size=700x335
2026-12-03 18:11:47 UTC  CROP  P04 P04_c01.jpg scan_box=1393,82,1686,175 size=700x222
2026-12-03 18:11:47 UTC  CROP  P08 P08_c01.jpg scan_box=786,865,1413,966 size=700x113
2026-12-03 18:11:47 UTC  CROP  P14 P14_c01.jpg scan_box=258,1874,511,1975 size=700x279
2026-12-03 18:11:47 UTC  CROP  P17 P17_c01.jpg scan_box=15,299,543,627 size=700x435 on=page
2026-12-03 18:11:47 UTC  CROP  P17 P17_c02.jpg scan_box=7,491,543,934 size=700x579 on=page
2026-12-03 18:11:48 UTC  CROP  P18 P18_c01.jpg scan_box=19,1788,559,2324 size=700x695 on=page
2026-12-03 18:13:14 UTC  READINGS  places=6 letters=6 seen_sha256=57406f001b54705461a9b7301833f7996b0c8d0d6883514cac7fa2024e05fd0f
2026-12-03 18:14:21 UTC  CROP  P17 P17_c03.jpg scan_box=251,347,655,635 size=700x499 on=page
2026-12-03 18:14:21 UTC  CROP  X01 X01_c01.jpg scan_box=1223,677,1433,766 size=700x297 on=G03
2026-12-03 18:16:34 UTC  APPLY  places=6 changed=6 page_sha256=190379cf533046f8db8a255a913aecd1d9d5ad994d8d1558165abab7df48d6e9 answers_sha256=a2de6e8744c07d38f77a19356403ac37b4a05dd3581036c4c81e6a106ebbfe86 unknown_commands=0
2026-12-03 18:16:35 UTC  DONE  all conditions hold
```
