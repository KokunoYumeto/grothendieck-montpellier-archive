# How the run worked: Q157x4_14_157-4_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_14_157-4_069

Page: cote 157-4, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 17:34:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:20:39 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=13
2026-12-03 17:21:13 UTC  CROP  P04 P04_c01.jpg scan_box=206,598,542,684 size=700x179
2026-12-03 17:21:14 UTC  CROP  P05 P05_c01.jpg scan_box=1028,653,1164,764 size=700x571
2026-12-03 17:21:14 UTC  CROP  P05 P05_c02.jpg scan_box=1309,642,1472,757 size=700x494
2026-12-03 17:21:15 UTC  CROP  P06 P06_c01.jpg scan_box=1199,746,1526,861 size=700x246
2026-12-03 17:21:15 UTC  CROP  P10 P10_c01.jpg scan_box=808,1426,931,1533 size=700x609
2026-12-03 17:22:11 UTC  READINGS  places=4 letters=4 seen_sha256=a43078b53f7648d563d0ecb9c00bc7fc54642f5c4eb9bac485a0636b9297bbdd
2026-12-03 17:22:50 UTC  CROP  P05 P05_c03.jpg scan_box=423,694,718,802 size=700x256
2026-12-03 17:22:51 UTC  CROP  X01 X01_c01.jpg scan_box=1300,256,1449,345 size=700x418 on=G02
2026-12-03 17:23:51 UTC  APPLY  places=4 changed=5 page_sha256=38c9af9687ed11e8574c184dd5ce3fe4ef81c954f1f68dda630c7f66b1618ed6 answers_sha256=83b0ea2ac2e2522cd1f65b9ec257a661241c58f615998166aeb4eb8d955cafe6 unknown_commands=0
2026-12-03 17:23:51 UTC  DONE  all conditions hold
2026-12-03 17:34:34 UTC  DONE  all conditions hold
```
