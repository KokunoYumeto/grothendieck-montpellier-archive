# How the run worked: Q142s_02_142_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_02_142_014

Page: cote 142, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 16:37:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: P19 (none (G03 x0.60)).

## The log

```
2026-12-02 15:58:31 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=30
2026-12-02 16:01:01 UTC  CROP  P01 P01_c01.jpg scan_box=523,33,858,152 size=700x249
2026-12-02 16:01:01 UTC  CROP  P02 P02_c01.jpg scan_box=540,180,941,306 size=700x220
2026-12-02 16:01:01 UTC  CROP  P09 P09_c01.jpg scan_box=1158,511,1411,591 size=700x221
2026-12-02 16:01:01 UTC  CROP  P10 P10_c01.jpg scan_box=1517,498,1607,577 size=700x614
2026-12-02 16:01:02 UTC  CROP  P14 P14_c01.jpg scan_box=1430,832,1543,919 size=700x539
2026-12-02 16:01:02 UTC  CROP  P15 P15_c01.jpg scan_box=208,1013,561,1163 size=700x297
2026-12-02 16:01:02 UTC  CROP  P18 P18_c01.jpg scan_box=537,1174,1060,1313 size=700x186
2026-12-02 16:01:02 UTC  CROP  P22 P22_c01.jpg scan_box=1152,1402,1405,1496 size=700x260
2026-12-02 16:01:02 UTC  CROP  P23 P23_c01.jpg scan_box=1505,1402,1653,1479 size=700x364
2026-12-02 16:01:02 UTC  CROP  P30 P30_c01.jpg scan_box=906,2125,1178,2236 size=700x286
2026-12-02 16:01:02 UTC  CROP  P32 P32_c01.jpg scan_box=14,506,296,761 size=700x633
2026-12-02 16:01:03 UTC  CROP  P32 P32_c02.jpg scan_box=19,725,374,1175 size=552x700
2026-12-02 16:01:03 UTC  CROP  X01 X01_c01.jpg scan_box=1058,686,1430,784 size=700x184 on=G02
2026-12-02 16:01:03 UTC  CROP  X02 X02_c01.jpg scan_box=767,1392,1221,1839 size=700x689 on=G03
2026-12-02 16:02:26 UTC  CROP  X02 X02_c02.jpg scan_box=825,1606,1151,1765 size=700x341 on=G03
2026-12-02 16:04:37 UTC  READINGS  places=13 letters=16 seen_sha256=c515b0005e3af0a860d47594e6a06c9fc184df05fd50b5067083fd0df04f9702
2026-12-02 16:24:03 UTC  CROP  X03 X03_c01.jpg scan_box=3,494,419,706 size=700x357 on=page.jpg
2026-12-02 16:24:04 UTC  CROP  X04 X04_c01.jpg scan_box=603,1288,943,1374 size=700x177 on=G03
2026-12-02 16:28:25 UTC  APPLY  places=13 changed=11 page_sha256=8ae72fbd7e023bafacff8e42f81657846448787f91c71ae66f375ee8cc8be7ef answers_sha256=d8accfaecf14200a7cb5b6d34799e86a209d9691ad38da16f267d812d7544138 unknown_commands=0
2026-12-02 16:28:25 UTC  DONE  all conditions hold
2026-12-02 16:37:17 UTC  DONE  all conditions hold
```
