# How the run worked: Q157x1_04_157-1_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_04_157-1_019

Page: cote 157-1, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:21:45 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=17
2026-12-03 18:22:32 UTC  CROP  P01 P01_c01.jpg scan_box=401,148,485,196 size=700x400
2026-12-03 18:22:32 UTC  CROP  P06 P06_c01.jpg scan_box=1477,885,1667,983 size=700x361
2026-12-03 18:22:32 UTC  CROP  P07 P07_c01.jpg scan_box=253,1070,352,1154 size=700x594
2026-12-03 18:22:32 UTC  CROP  P08 P08_c01.jpg scan_box=506,1028,622,1133 size=700x634
2026-12-03 18:22:33 UTC  CROP  P09 P09_c01.jpg scan_box=1029,1001,1264,1090 size=700x265
2026-12-03 18:22:33 UTC  CROP  P11 P11_c01.jpg scan_box=265,1690,450,1760 size=700x265
2026-12-03 18:22:33 UTC  CROP  P14 P14_c01.jpg scan_box=468,1756,590,1862 size=700x608
2026-12-03 18:22:33 UTC  CROP  P16 P16_c01.jpg scan_box=1136,2024,1450,2098 size=700x165
2026-12-03 18:22:33 UTC  CROP  P18 P18_c01.jpg scan_box=8,1430,400,1947 size=531x700 on=page.jpg
2026-12-03 18:22:33 UTC  CROP  P18 P18_c02.jpg scan_box=264,1017,665,1535 size=542x700 on=page.jpg
2026-12-03 18:24:01 UTC  READINGS  places=9 letters=9 seen_sha256=491633cc74fa42d15076eafada28f372fabd462394c7c319941675d3afbcc1a6
2026-12-03 18:25:07 UTC  CROP  X01 X01_c01.jpg scan_box=425,697,523,746 size=700x350 on=G02
2026-12-03 18:25:08 UTC  CROP  X02 X02_c01.jpg scan_box=406,1296,485,1338 size=700x372 on=G03
2026-12-03 18:25:48 UTC  APPLY  places=9 changed=9 page_sha256=72458c59e38a3d04e650c333bfd7b576f9db231e219a05d5223860d22a793b61 answers_sha256=3878f6fbb44167edb8463d261f98ba4eb2462e87890cdce963b93b177423e4fa unknown_commands=0
2026-12-03 18:25:48 UTC  DONE  all conditions hold
```
