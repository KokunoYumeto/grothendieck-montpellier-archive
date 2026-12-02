# How the run worked: Q94_03_94_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_03_94_018

Page: cote 94, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:58 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=14
2026-12-02 12:19:22 UTC  CROP  P01 P01_c01.jpg scan_box=1246,134,1475,198 size=700x196
2026-12-02 12:19:22 UTC  CROP  P02 P02_c01.jpg scan_box=447,202,596,264 size=700x291
2026-12-02 12:19:22 UTC  CROP  P06 P06_c01.jpg scan_box=118,591,317,714 size=700x433 on=page.jpg
2026-12-02 12:19:22 UTC  CROP  P08 P08_c01.jpg scan_box=823,857,1109,939 size=700x201
2026-12-02 12:19:23 UTC  CROP  P10 P10_c01.jpg scan_box=452,1073,746,1135 size=700x148
2026-12-02 12:19:23 UTC  CROP  P11 P11_c01.jpg scan_box=929,1106,1141,1196 size=700x297
2026-12-02 12:19:23 UTC  CROP  P12 P12_c01.jpg scan_box=1393,1447,1622,1526 size=700x241
2026-12-02 12:19:23 UTC  CROP  P13 P13_c01.jpg scan_box=361,1535,568,1620 size=700x287
2026-12-02 12:19:23 UTC  CROP  P14 P14_c01.jpg scan_box=595,1798,825,1895 size=700x295
2026-12-02 12:19:24 UTC  CROP  P14 P14_c02.jpg scan_box=641,1892,1065,1971 size=700x130
2026-12-02 12:19:24 UTC  CROP  P15 P15_c01.jpg scan_box=7,274,500,572 size=700x423 on=page.jpg
2026-12-02 12:19:24 UTC  CROP  P15 P15_c02.jpg scan_box=7,480,454,824 size=700x539 on=page.jpg
2026-12-02 12:21:09 UTC  READINGS  places=11 letters=22 seen_sha256=636b1b6f7cba5ddbe23f5645f7e71c12611a24fa617a7dad156fabea3e55c305
2026-12-02 12:22:52 UTC  CROP  P15 P15_c03.jpg scan_box=15,316,321,507 size=700x437 on=page.jpg
2026-12-02 12:24:34 UTC  APPLY  places=11 changed=5 page_sha256=ecf5c69143814c457986c3846216421b43960211d6a06c1a7340aabb52ed051d answers_sha256=cbbfd32ab199fc7abfb003bcd593b0982c10121d8a411b9c1a6993dbe222d43a unknown_commands=0
2026-12-02 12:24:34 UTC  DONE  all conditions hold
2026-12-02 12:45:59 UTC  DONE  all conditions hold
```
