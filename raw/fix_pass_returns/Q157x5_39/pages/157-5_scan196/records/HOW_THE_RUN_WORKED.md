# How the run worked: Q157x5_39_157-5_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_39_157-5_196

Page: cote 157-5, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:25 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=28
2026-12-03 15:27:21 UTC  CROP  P01 P01_c01.jpg scan_box=832,72,1173,136 size=700x131
2026-12-03 15:27:21 UTC  CROP  P02 P02_c01.jpg scan_box=646,120,941,232 size=700x266
2026-12-03 15:27:22 UTC  CROP  P03 P03_c01.jpg scan_box=972,165,1327,221 size=700x110
2026-12-03 15:27:22 UTC  CROP  P04 P04_c01.jpg scan_box=996,224,1575,305 size=700x98
2026-12-03 15:27:22 UTC  CROP  P05 P05_c01.jpg scan_box=1099,295,1649,416 size=700x154
2026-12-03 15:27:22 UTC  CROP  P11 P11_c01.jpg scan_box=1238,759,1505,882 size=700x322
2026-12-03 15:27:23 UTC  CROP  P15 P15_c01.jpg scan_box=1031,1253,1643,1392 size=700x159
2026-12-03 15:27:23 UTC  CROP  P20 P20_c01.jpg scan_box=981,1539,1656,1653 size=700x118
2026-12-03 15:27:23 UTC  CROP  P23 P23_c01.jpg scan_box=519,1783,1282,1911 size=700x117 on=page.jpg
2026-12-03 15:27:24 UTC  CROP  P26 P26_c01.jpg scan_box=1011,2080,1190,2154 size=700x289 on=G04
2026-12-03 15:28:14 UTC  CROP  P23 P23_c02.jpg scan_box=1042,1747,1318,1867 size=700x304 on=page.jpg
2026-12-03 15:28:26 UTC  CROP  P23 P23_c03.jpg scan_box=1178,1719,1450,1859 size=700x360 on=page.jpg
2026-12-03 15:28:56 UTC  READINGS  places=10 letters=10 seen_sha256=e3d0e2cf6085fa48e40168f69f37ebbb30f0fb10438f27bfb7d93c0024d44e8c
2026-12-03 15:31:27 UTC  APPLY  places=10 changed=7 page_sha256=244224b079ebf96c2b59f64a484bb8278399fda3652461b55d8714485a64fc60 answers_sha256=d0c87c2c5d19e71c42825d7967965693995748af05591552341a4e8ebf52c1a0 unknown_commands=0
2026-12-03 15:31:27 UTC  DONE  all conditions hold
```
