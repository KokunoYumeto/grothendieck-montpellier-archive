# How the run worked: Q25_09_25_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_09_25_039

Page: cote 25, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:38 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=24
2026-12-03 20:16:46 UTC  CROP  P08 P08_c01.jpg scan_box=1326,333,1513,400 size=700x251
2026-12-03 20:16:46 UTC  CROP  P10 P10_c01.jpg scan_box=1541,336,1663,403 size=700x384
2026-12-03 20:16:46 UTC  CROP  P11 P11_c01.jpg scan_box=233,414,655,495 size=700x134
2026-12-03 20:16:46 UTC  CROP  P11 P11_c02.jpg scan_box=628,408,978,495 size=700x174
2026-12-03 20:16:46 UTC  CROP  P13 P13_c01.jpg scan_box=585,482,723,567 size=700x431
2026-12-03 20:16:46 UTC  CROP  P15 P15_c01.jpg scan_box=987,606,1176,703 size=700x359
2026-12-03 20:16:46 UTC  CROP  P18 P18_c01.jpg scan_box=278,819,627,872 size=700x106
2026-12-03 20:16:47 UTC  CROP  P19 P19_c01.jpg scan_box=339,858,863,922 size=700x85
2026-12-03 20:16:47 UTC  CROP  P19 P19_c02.jpg scan_box=844,844,1312,911 size=700x100
2026-12-03 20:16:47 UTC  CROP  P23 P23_c01.jpg scan_box=1283,1123,1471,1195 size=700x268
2026-12-03 20:16:58 UTC  READINGS  places=8 letters=8 seen_sha256=142ad669a680704a1453993ec42eb800af571751aa4830a74385024cac2efe02
2026-12-03 20:17:02 UTC  CROP  X01 X01_c01.jpg scan_box=427,187,561,278 size=700x475 on=G01
2026-12-03 20:17:02 UTC  CROP  X02 X02_c01.jpg scan_box=1130,189,1287,270 size=700x361 on=G01
2026-12-03 20:17:02 UTC  CROP  X03 X03_c01.jpg scan_box=1516,1328,1681,1398 size=700x297 on=G04
2026-12-03 20:17:29 UTC  APPLY  places=8 changed=8 page_sha256=0cc3d2a8a4777a7e57b0abf885fc9b5cd81e893cc5ce14a1246c4595fdf3b438 answers_sha256=ff365bad8032cb24148b963e66c1b1d08a3fba654b4c58a0f42bd28c3c49ff41 unknown_commands=0
2026-12-03 20:17:29 UTC  DONE  all conditions hold
2026-12-03 20:18:43 UTC  DONE  all conditions hold
```
