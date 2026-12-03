# How the run worked: Q157x3_60_157-3_301

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_60_157-3_301

Page: cote 157-3, scan 301. Written by tools/done.py from out/progress.log, 2026-12-03 17:21:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:16:40 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=11
2026-12-03 17:18:14 UTC  CROP  P01 P01_c01.jpg scan_box=262,224,331,284 size=700x609
2026-12-03 17:18:14 UTC  CROP  P01 P01_c02.jpg scan_box=563,225,837,308 size=700x212
2026-12-03 17:18:14 UTC  CROP  P01 P01_c03.jpg scan_box=836,219,1168,325 size=700x223
2026-12-03 17:18:14 UTC  CROP  P03 P03_c01.jpg scan_box=1069,597,1159,661 size=700x498
2026-12-03 17:18:14 UTC  CROP  P06 P06_c01.jpg scan_box=301,1445,570,1539 size=700x245
2026-12-03 17:18:14 UTC  CROP  P06 P06_c02.jpg scan_box=293,1531,616,1682 size=700x327
2026-12-03 17:18:15 UTC  CROP  P10 P10_c01.jpg scan_box=727,1834,1081,1973 size=700x275 on=G05
2026-12-03 17:19:03 UTC  READINGS  places=4 letters=4 seen_sha256=b50dea2f899fbd66740a1ca714367a04b49438fd37fab8a90519220eb405b096
2026-12-03 17:21:06 UTC  APPLY  places=4 changed=3 page_sha256=aa4b3d93d5e85b84adbb34ae87a321f92d7d01a66b8644e46c309519b418719e answers_sha256=db5f6f91ab73d0b3ef775be18610fd4ef150771dce4c37a0391bbcc4f342aeaf unknown_commands=0
2026-12-03 17:21:06 UTC  DONE  all conditions hold
2026-12-03 17:21:44 UTC  DONE  all conditions hold
```
