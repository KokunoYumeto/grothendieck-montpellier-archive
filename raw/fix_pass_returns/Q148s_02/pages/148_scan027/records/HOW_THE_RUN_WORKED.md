# How the run worked: Q148s_02_148_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_02_148_027

Page: cote 148, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 16:04:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:30 UTC  PLACES  places=12 pictures=1 his=0 placed_by_map=0
2026-12-02 15:59:48 UTC  CROP  P01 P01_c01.jpg scan_box=74,1080,322,1208 size=700x361 on=page.jpg
2026-12-02 15:59:48 UTC  CROP  P02 P02_c01.jpg scan_box=795,160,1123,420 size=700x555 on=page.jpg
2026-12-02 15:59:49 UTC  CROP  P03 P03_c01.jpg scan_box=1254,172,1678,435 size=700x434 on=page.jpg
2026-12-02 15:59:49 UTC  CROP  P04 P04_c01.jpg scan_box=1281,238,1585,345 size=700x246 on=page.jpg
2026-12-02 15:59:49 UTC  CROP  P05 P05_c01.jpg scan_box=128,608,395,820 size=700x556
2026-12-02 15:59:50 UTC  CROP  P06 P06_c01.jpg scan_box=768,392,1150,551 size=700x291 on=page.jpg
2026-12-02 15:59:50 UTC  CROP  P08 P08_c01.jpg scan_box=125,601,327,688 size=700x301
2026-12-02 15:59:51 UTC  CROP  P09 P09_c01.jpg scan_box=1152,633,1478,725 size=700x198
2026-12-02 15:59:51 UTC  CROP  P10 P10_c01.jpg scan_box=1211,760,1409,870 size=700x389
2026-12-02 15:59:51 UTC  CROP  P11 P11_c01.jpg scan_box=1505,631,1734,722 size=700x278
2026-12-02 15:59:52 UTC  CROP  P12 P12_c01.jpg scan_box=1570,767,1740,868 size=700x416
2026-12-02 15:59:52 UTC  CROP  P13 P13_c01.jpg scan_box=1418,883,1740,988 size=700x228 on=page.jpg
2026-12-02 16:00:50 UTC  CROP  P05 P05_c02.jpg scan_box=387,928,706,1205 size=700x608 on=page.jpg
2026-12-02 16:00:50 UTC  CROP  P06 P06_c02.jpg scan_box=786,943,1126,1217 size=700x564 on=page.jpg
2026-12-02 16:00:50 UTC  CROP  P02 P02_c02.jpg scan_box=1609,1130,1722,1232 size=700x632 on=page.jpg
2026-12-02 16:01:43 UTC  READINGS  places=12 letters=12 seen_sha256=7d9c8e3b9bd78aae088a3d88f35d9fb99205dc407e049dac7f7daccffb20dcf8
2026-12-02 16:03:34 UTC  CROP  P01 P01_c02.jpg scan_box=151,220,340,417 size=672x700 on=page.jpg
2026-12-02 16:03:34 UTC  CROP  P02 P02_c03.jpg scan_box=151,574,575,1086 size=580x700 on=page.jpg
2026-12-02 16:03:35 UTC  CROP  P03 P03_c02.jpg scan_box=855,514,1278,866 size=700x583 on=page.jpg
2026-12-02 16:03:35 UTC  CROP  P04 P04_c02.jpg scan_box=1382,505,1675,801 size=693x700 on=page.jpg
2026-12-02 16:03:36 UTC  CROP  P05 P05_c03.jpg scan_box=1153,869,1445,1146 size=700x664 on=page.jpg
2026-12-02 16:03:36 UTC  CROP  X01 X01_c01.jpg scan_box=1275,241,1451,342 size=700x402 on=page.jpg
2026-12-02 16:04:56 UTC  APPLY  places=12 changed=7 page_sha256=e1449f329aaef131ffa56cd32938884eeb6ca70ec98f1d4745ece12cf45f5d96 answers_sha256=db226583a716ac40508777aba4aab2137813e1ce93b8698f969e5389f6f8ad3e unknown_commands=0
2026-12-02 16:04:57 UTC  DONE  all conditions hold
```
