# How the run worked: Q157x3_52_157-3_260

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_52_157-3_260

Page: cote 157-3, scan 260. Written by tools/done.py from out/progress.log, 2026-12-03 18:29:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:22:17 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=19
2026-12-03 18:23:11 UTC  CROP  P06 P06_c01.jpg scan_box=663,949,789,1047 size=700x544
2026-12-03 18:23:11 UTC  CROP  P07 P07_c01.jpg scan_box=238,1090,489,1172 size=700x229
2026-12-03 18:23:12 UTC  CROP  P10 P10_c01.jpg scan_box=562,1380,684,1490 size=700x631
2026-12-03 18:23:12 UTC  CROP  P10 P10_c02.jpg scan_box=730,1357,839,1458 size=700x649
2026-12-03 18:23:12 UTC  CROP  P14 P14_c01.jpg scan_box=1248,1555,1359,1656 size=700x637
2026-12-03 18:23:12 UTC  CROP  P19 P19_c01.jpg scan_box=587,2238,710,2334 size=700x546
2026-12-03 18:23:12 UTC  CROP  P19 P19_c02.jpg scan_box=1141,2205,1369,2294 size=700x273
2026-12-03 18:23:55 UTC  READINGS  places=5 letters=5 seen_sha256=6dff71ddee93bfd05789d805b266f7d50dd8d670228d998faa0dc5fafa14909f
2026-12-03 18:25:00 UTC  APPLY  places=5 changed=5 page_sha256=16ffbfe81bc39ef9549e3d2c5f8fd885e85ae83867478ff255ccfa9f6e6a29e9 answers_sha256=f8eb70f44650acb5a07f1ac5901e39d6ace2f3d5148d9959aca53376e7ec7306 unknown_commands=0
2026-12-03 18:25:00 UTC  DONE  all conditions hold
2026-12-03 18:29:21 UTC  DONE  all conditions hold
```
