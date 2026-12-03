# How the run worked: Q157x2_25_157-2_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_25_157-2_124

Page: cote 157-2, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:47 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=22
2026-12-03 15:26:32 UTC  CROP  P01 P01_c01.jpg scan_box=558,115,817,181 size=700x178
2026-12-03 15:26:33 UTC  CROP  P03 P03_c01.jpg scan_box=323,369,928,475 size=700x123
2026-12-03 15:26:33 UTC  CROP  P03 P03_c02.jpg scan_box=1001,351,1322,578 size=700x495
2026-12-03 15:26:33 UTC  CROP  P05 P05_c01.jpg scan_box=272,1003,810,1095 size=700x120
2026-12-03 15:26:34 UTC  CROP  P08 P08_c01.jpg scan_box=1318,1032,1426,1134 size=700x661
2026-12-03 15:26:34 UTC  CROP  P09 P09_c01.jpg scan_box=591,1334,1175,1457 size=700x147
2026-12-03 15:26:34 UTC  CROP  P09 P09_c02.jpg scan_box=1027,1452,1244,1549 size=700x313
2026-12-03 15:26:34 UTC  CROP  P11 P11_c01.jpg scan_box=1247,1514,1426,1605 size=700x356
2026-12-03 15:26:34 UTC  CROP  P21 P21_c01.jpg scan_box=644,2238,992,2338 size=700x201
2026-12-03 15:26:35 UTC  CROP  P21 P21_c02.jpg scan_box=993,2229,1145,2334 size=700x484
2026-12-03 15:26:35 UTC  CROP  X01 X01_c01.jpg scan_box=968,210,1009,288 size=368x700 on=G02
2026-12-03 15:27:35 UTC  READINGS  places=7 letters=7 seen_sha256=0a419718aba732b7247fadc4d659f57b458d2648ca6bdf098bc9902bab7042af
2026-12-03 15:30:10 UTC  APPLY  places=7 changed=6 page_sha256=d6a0d4e4e6204370d7ebf1be94f0c12ec2181f8078723ce4dbcae6644d3d7fb4 answers_sha256=74882a7c38ad6ab4b0fe090ad722e1638d9c2d97f058567dcbeb2d5d8624e2ad unknown_commands=0
2026-12-03 15:30:10 UTC  DONE  all conditions hold
```
