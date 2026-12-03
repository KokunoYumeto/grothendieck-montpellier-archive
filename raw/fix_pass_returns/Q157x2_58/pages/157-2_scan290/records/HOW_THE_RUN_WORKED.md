# How the run worked: Q157x2_58_157-2_290

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_58_157-2_290

Page: cote 157-2, scan 290. Written by tools/done.py from out/progress.log, 2026-12-03 17:10:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:37 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=11
2026-12-03 17:08:18 UTC  CROP  P02 P02_c01.jpg scan_box=546,687,869,782 size=700x206
2026-12-03 17:08:18 UTC  CROP  P04 P04_c01.jpg scan_box=1460,1001,1605,1098 size=700x468
2026-12-03 17:08:18 UTC  CROP  P05 P05_c01.jpg scan_box=254,1153,434,1236 size=700x323
2026-12-03 17:08:19 UTC  CROP  P07 P07_c01.jpg scan_box=758,1283,897,1332 size=700x247
2026-12-03 17:08:19 UTC  CROP  P07 P07_c02.jpg scan_box=900,1250,1022,1336 size=700x493
2026-12-03 17:08:19 UTC  CROP  P10 P10_c01.jpg scan_box=1336,2010,1501,2080 size=700x297
2026-12-03 17:08:19 UTC  CROP  P11 P11_c01.jpg scan_box=1332,2167,1579,2243 size=700x215 on=G04
2026-12-03 17:09:32 UTC  CROP  X01 X01_c01.jpg scan_box=765,437,991,508 size=700x220 on=G01
2026-12-03 17:09:52 UTC  READINGS  places=5 letters=5 seen_sha256=7252513bb3127cbdf14cebbba118ac1b03f5cc0df17dc2aff2d13ee4bfcf0341
2026-12-03 17:10:38 UTC  APPLY  places=5 changed=4 page_sha256=a45ae6bc6acefc6b341034f33dde71da4d13bbf73e1ec24e0a3c07c01fd0dfe9 answers_sha256=f1ff697d969518b53c67d9edae61aefa2d5bc1ac2748a5809957c4fd8086a095 unknown_commands=0
2026-12-03 17:10:39 UTC  DONE  all conditions hold
```
