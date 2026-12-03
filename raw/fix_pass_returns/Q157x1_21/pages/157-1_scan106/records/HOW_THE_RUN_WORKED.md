# How the run worked: Q157x1_21_157-1_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_21_157-1_106

Page: cote 157-1, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 16:26:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:11:38 UTC  PLACES  places=3 pictures=7 his=0 placed_by_map=11
2026-12-03 16:12:42 UTC  CROP  P06 P06_c01.jpg scan_box=542,667,819,763 size=700x243
2026-12-03 16:12:43 UTC  CROP  P06 P06_c02.jpg scan_box=823,648,1241,744 size=700x161
2026-12-03 16:12:43 UTC  CROP  P09 P09_c01.jpg scan_box=648,1093,1006,1183 size=700x176
2026-12-03 16:12:43 UTC  CROP  P09 P09_c02.jpg scan_box=1002,1067,1363,1163 size=700x186
2026-12-03 16:12:43 UTC  CROP  P12 P12_c01.jpg scan_box=15,1125,351,1481 size=661x700 on=page.jpg
2026-12-03 16:12:43 UTC  CROP  P12 P12_c02.jpg scan_box=191,1133,327,1297 size=580x700 on=page.jpg
2026-12-03 16:14:24 UTC  CROP  P06 P06_c03.jpg scan_box=1122,652,1201,741 size=621x700
2026-12-03 16:15:36 UTC  READINGS  places=3 letters=3 seen_sha256=cbc5cbddd5487c79b3f90af6719d1c113f76a0b70521b61a2023c1c4323b93d4
2026-12-03 16:19:37 UTC  APPLY  places=3 changed=3 page_sha256=9e468c1eb1d527b92aac3550a607bd75da73baae833b0498c0ce544af8a43047 answers_sha256=d8b969a560df475b98131cb4572b0754ae045c1d239778b27367f4dfd30f71bb unknown_commands=0
2026-12-03 16:19:37 UTC  DONE  all conditions hold
2026-12-03 16:26:05 UTC  DONE  all conditions hold
```
