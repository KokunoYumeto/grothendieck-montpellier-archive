# How the run worked: Q80_01_80_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_01_80_007

Page: cote 80, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:57 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=11
2026-12-02 13:21:16 UTC  CROP  P01 P01_c01.jpg scan_box=1167,200,1270,288 size=700x598
2026-12-02 13:21:16 UTC  CROP  P01 P01_c02.jpg scan_box=1310,187,1448,291 size=700x528
2026-12-02 13:21:16 UTC  CROP  P01 P01_c03.jpg scan_box=539,100,789,216 size=700x325
2026-12-02 13:21:17 UTC  CROP  P02 P02_c01.jpg scan_box=218,285,507,375 size=700x218
2026-12-02 13:21:17 UTC  CROP  P03 P03_c01.jpg scan_box=955,818,1070,941 size=654x700
2026-12-02 13:21:17 UTC  CROP  P03 P03_c02.jpg scan_box=1310,832,1437,940 size=700x595
2026-12-02 13:21:17 UTC  CROP  P04 P04_c01.jpg scan_box=551,1059,787,1200 size=700x418
2026-12-02 13:21:17 UTC  CROP  P04 P04_c02.jpg scan_box=895,1112,1030,1252 size=675x700
2026-12-02 13:21:17 UTC  CROP  P05 P05_c01.jpg scan_box=395,1386,569,1536 size=700x603
2026-12-02 13:21:18 UTC  CROP  P06 P06_c01.jpg scan_box=575,1582,682,1717 size=555x700
2026-12-02 13:21:18 UTC  CROP  P08 P08_c01.jpg scan_box=879,1758,1216,1856 size=700x204
2026-12-02 13:21:18 UTC  CROP  X01 X01_c01.jpg scan_box=519,2039,639,2125 size=700x502 on=G04
2026-12-02 13:22:36 UTC  READINGS  places=7 letters=14 seen_sha256=726ba20e227489e4fa9bd6864fc4846700b5c23393a099ac0edf054a396e75c6
2026-12-02 13:24:49 UTC  APPLY  places=7 changed=3 page_sha256=4fd15a72b590bebdd9ca43a4b04d925f447808c5f92d5d820bdac0c0b0b92972 answers_sha256=960d8fae59d7820eb6238d3a74e972ff5bf9fe53e6428006ab690cc2c06482f1 unknown_commands=0
2026-12-02 13:24:49 UTC  DONE  all conditions hold
2026-12-02 13:27:32 UTC  DONE  all conditions hold
2026-12-02 13:28:43 UTC  DONE  all conditions hold
```
