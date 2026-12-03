# How the run worked: Q157x3_35_157-3_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_35_157-3_172

Page: cote 157-3, scan 172. Written by tools/done.py from out/progress.log, 2026-12-03 18:11:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:57 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=10
2026-12-03 18:09:37 UTC  CROP  P02 P02_c01.jpg scan_box=986,215,1206,284 size=700x220
2026-12-03 18:09:37 UTC  CROP  P03 P03_c01.jpg scan_box=787,365,866,450 size=651x700
2026-12-03 18:09:38 UTC  CROP  P03 P03_c02.jpg scan_box=722,521,816,585 size=700x477
2026-12-03 18:09:38 UTC  CROP  P03 P03_c03.jpg scan_box=287,431,397,510 size=700x503
2026-12-03 18:09:38 UTC  CROP  P04 P04_c01.jpg scan_box=634,848,826,1000 size=700x554 on=page.jpg
2026-12-03 18:09:38 UTC  CROP  P05 P05_c01.jpg scan_box=699,1377,828,1509 size=684x700
2026-12-03 18:09:38 UTC  CROP  P07 P07_c01.jpg scan_box=342,1984,427,2070 size=692x700
2026-12-03 18:10:02 UTC  READINGS  places=5 letters=5 seen_sha256=055e9146acad7c36cde26ea8e9359db4e1a3fb1e2f0bd652d358304f1384f65f
2026-12-03 18:10:49 UTC  CROP  P03 P03_c04.jpg scan_box=1588,2230,1664,2302 size=700x663 on=G04
2026-12-03 18:11:36 UTC  APPLY  places=5 changed=4 page_sha256=a4407b9b96893ab666fb2eb9b4f9d275924d915ce9438dd36d7641e70c732e1a answers_sha256=81228d81262d4f47e0d975077a47f858a61adda9fda387b88e541ce1b5fae104 unknown_commands=0
2026-12-03 18:11:36 UTC  DONE  all conditions hold
```
