# How the run worked: Q157x1_38_157-1_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_38_157-1_191

Page: cote 157-1, scan 191. Written by tools/done.py from out/progress.log, 2026-12-03 18:37:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:33:07 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=34
2026-12-03 18:33:43 UTC  CROP  P05 P05_c01.jpg scan_box=382,322,790,443 size=700x208
2026-12-03 18:33:43 UTC  CROP  P10 P10_c01.jpg scan_box=505,670,870,797 size=700x244
2026-12-03 18:33:43 UTC  CROP  P10 P10_c02.jpg scan_box=443,514,712,678 size=700x427
2026-12-03 18:33:43 UTC  CROP  P13 P13_c01.jpg scan_box=1426,726,1662,820 size=700x279
2026-12-03 18:33:44 UTC  CROP  P17 P17_c01.jpg scan_box=882,1289,1347,1384 size=700x143
2026-12-03 18:33:44 UTC  CROP  P21 P21_c01.jpg scan_box=785,1482,992,1612 size=700x440
2026-12-03 18:33:44 UTC  CROP  P23 P23_c01.jpg scan_box=166,1730,340,1839 size=700x439
2026-12-03 18:33:44 UTC  CROP  P27 P27_c01.jpg scan_box=800,1892,880,1965 size=700x639
2026-12-03 18:33:44 UTC  CROP  P34 P34_c01.jpg scan_box=778,2235,890,2311 size=700x475
2026-12-03 18:35:02 UTC  READINGS  places=8 letters=8 seen_sha256=16de9302db0f4326bd48a9ad025a21ffdc94a3fee9d2723a8b55c95cd127fd36
2026-12-03 18:37:37 UTC  APPLY  places=8 changed=4 page_sha256=968e3933d38d5ae8329e8de4e0e722d24e38a6a887b0702387d90a0f44fb7ea8 answers_sha256=14bbdfdb6092ce00e6b30a28ffa63f6d49b2aeb02af8463fc1deb84a4833a68a unknown_commands=0
2026-12-03 18:37:38 UTC  DONE  all conditions hold
```
