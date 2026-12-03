# How the run worked: Q157x4_63_157-4_317

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_63_157-4_317

Page: cote 157-4, scan 317. Written by tools/done.py from out/progress.log, 2026-12-03 16:13:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:21 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=14
2026-12-03 15:58:54 UTC  CROP  P01 P01_c01.jpg scan_box=527,158,1129,294 size=700x158
2026-12-03 15:58:54 UTC  CROP  P01 P01_c02.jpg scan_box=1122,136,1673,257 size=700x154
2026-12-03 15:58:54 UTC  CROP  P02 P02_c01.jpg scan_box=1365,231,1665,332 size=700x236
2026-12-03 15:58:55 UTC  CROP  P03 P03_c01.jpg scan_box=1171,361,1393,449 size=700x277 on=G02
2026-12-03 15:58:55 UTC  CROP  P03 P03_c02.jpg scan_box=1458,351,1624,445 size=700x396 on=G02
2026-12-03 15:58:55 UTC  CROP  P08 P08_c01.jpg scan_box=1441,769,1606,858 size=700x378
2026-12-03 15:58:56 UTC  CROP  P10 P10_c01.jpg scan_box=1520,854,1606,924 size=700x570
2026-12-03 15:58:56 UTC  CROP  P11 P11_c01.jpg scan_box=332,1026,699,1155 size=700x246
2026-12-03 15:58:56 UTC  CROP  P15 P15_c01.jpg scan_box=7,263,542,749 size=700x636 on=page.jpg
2026-12-03 15:58:57 UTC  CROP  P15 P15_c02.jpg scan_box=3,992,610,1483 size=700x566 on=page.jpg
2026-12-03 16:00:45 UTC  READINGS  places=7 letters=7 seen_sha256=935420231ed0b751f40725e23f18a1dbfdd2ca406a17d23950109ddebd6bb4cc
2026-12-03 16:01:21 UTC  CROP  X01 X01_c01.jpg scan_box=785,1296,1419,1523 size=700x251 on=G03
2026-12-03 16:01:21 UTC  CROP  X02 X02_c01.jpg scan_box=1396,1906,1645,2064 size=700x444 on=G03
2026-12-03 16:04:52 UTC  APPLY  places=7 changed=8 page_sha256=a728205e12ff25d6c6fb91508d8aba0b384e9cb3d77e5cefe84acccb047ddcb3 answers_sha256=e0df9253f9ec69a93c8406e0905ff71f200b5692ca5c1f0e0ed2d2415c25a734 unknown_commands=0
2026-12-03 16:04:52 UTC  DONE  all conditions hold
2026-12-03 16:13:27 UTC  DONE  all conditions hold
```
