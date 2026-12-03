# How the run worked: Q157x4_69_157-4_346

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_69_157-4_346

Page: cote 157-4, scan 346. Written by tools/done.py from out/progress.log, 2026-12-03 17:40:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:34 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=11
2026-12-03 17:06:36 UTC  CROP  P01 P01_c01.jpg scan_box=1039,71,1436,150 size=700x139
2026-12-03 17:06:36 UTC  CROP  P08 P08_c01.jpg scan_box=651,1598,768,1685 size=700x521
2026-12-03 17:06:37 UTC  CROP  P09 P09_c01.jpg scan_box=1179,1785,1292,1860 size=700x465
2026-12-03 17:06:37 UTC  CROP  P10 P10_c01.jpg scan_box=1194,1938,1335,2035 size=700x482
2026-12-03 17:06:37 UTC  CROP  P11 P11_c01.jpg scan_box=279,2184,968,2286 size=700x104
2026-12-03 17:06:37 UTC  CROP  P12 P12_c01.jpg scan_box=15,19,465,643 size=505x700 on=G01
2026-12-03 17:07:31 UTC  CROP  X01 X01_c01.jpg scan_box=616,1310,752,1390 size=700x412 on=G02
2026-12-03 17:08:34 UTC  CROP  P12 P12_c02.jpg scan_box=25,14,326,377 size=580x700 on=G01
2026-12-03 17:09:07 UTC  READINGS  places=6 letters=6 seen_sha256=c4838c0eedaf8e451cb2c726c6a3f8af90e97bb0f16c0b84f42608768e101fae
2026-12-03 17:10:41 UTC  APPLY  places=6 changed=4 page_sha256=3726e4b1b729b4ae8a4faa9d32f1c23702735c03c9d6195e18a2fdd382e4a69e answers_sha256=75599e47a852ea88a20dc1c8c240bcd471f6fd3d5b36d3ee15ae5548658b7a24 unknown_commands=0
2026-12-03 17:10:41 UTC  DONE  all conditions hold
2026-12-03 17:25:29 UTC  CROP  P03 P03_c01.jpg scan_box=232,292,329,368 size=700x548 on=G01
2026-12-03 17:27:11 UTC  APPLY  places=6 changed=5 page_sha256=4f36c98d8c77ec1efe0abd86f4f254dd1793fe8e81b3703531d4f1c1418c62a4 answers_sha256=89e3a7d3be5f4dc760d1b8d5aa358b07b43e2f4fa72465b0a9bef569abf3f124 unknown_commands=0
2026-12-03 17:27:11 UTC  DONE  all conditions hold
2026-12-03 17:40:32 UTC  DONE  all conditions hold
```
