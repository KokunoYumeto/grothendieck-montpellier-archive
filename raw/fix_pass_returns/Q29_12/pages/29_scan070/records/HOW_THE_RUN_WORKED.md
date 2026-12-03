# How the run worked: Q29_12_29_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_12_29_070

Page: cote 29, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:02 UTC  PLACES  places=8 pictures=5 his=1 placed_by_map=8
2026-12-03 15:25:39 UTC  CROP  P01 P01_c01.jpg scan_box=665,76,900,166 size=700x268
2026-12-03 15:25:40 UTC  CROP  P02 P02_c01.jpg scan_box=205,330,513,482 size=700x345 on=page.jpg
2026-12-03 15:25:40 UTC  CROP  P03 P03_c01.jpg scan_box=742,354,1066,430 size=700x164
2026-12-03 15:25:40 UTC  CROP  P03 P03_c02.jpg scan_box=1087,384,1669,460 size=700x91
2026-12-03 15:25:40 UTC  CROP  P05 P05_c01.jpg scan_box=900,614,1388,670 size=700x80
2026-12-03 15:25:41 UTC  CROP  P06 P06_c01.jpg scan_box=326,868,497,974 size=700x434
2026-12-03 15:25:41 UTC  CROP  P08 P08_c01.jpg scan_box=1039,842,1210,941 size=700x405
2026-12-03 15:25:41 UTC  CROP  P09 P09_c01.jpg scan_box=19,463,422,826 size=700x631 on=M01
2026-12-03 15:25:41 UTC  CROP  P10 P10_c01.jpg scan_box=30,1089,593,1564 size=700x591 on=page.jpg
2026-12-03 15:25:42 UTC  CROP  P10 P10_c02.jpg scan_box=19,1476,548,1879 size=700x533 on=page.jpg
2026-12-03 15:25:42 UTC  CROP  P10 P10_c03.jpg scan_box=376,1138,844,1560 size=700x631 on=page.jpg
2026-12-03 15:27:26 UTC  READINGS  places=8 letters=14 seen_sha256=bc200de101659718c71d9f0a82fb9f218e76f7acb4ab44297fe42192fef66e53
2026-12-03 15:28:36 UTC  CROP  P03 P03_c03.jpg scan_box=1542,416,1683,469 size=700x263
2026-12-03 15:31:15 UTC  APPLY  places=8 changed=5 page_sha256=8088fa22350e858f7eba283083dfbc718f87188cb0c1c8e6d96e58fdcef97d1d answers_sha256=08a334e0fac46fafe267a16e7c6d0eddd3a92e0e2bcb3126c9b8ac1d897a7dd3 unknown_commands=0
2026-12-03 15:31:15 UTC  DONE  all conditions hold
```
