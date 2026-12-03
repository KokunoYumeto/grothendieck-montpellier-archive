# How the run worked: Q14_16_14_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_16_14_114

Page: cote 14, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:19:27 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=1
2026-12-03 08:20:03 UTC  CROP  P01 P01_c01.jpg scan_box=579,292,1305,502 size=700x202
2026-12-03 08:20:03 UTC  CROP  P01 P01_c02.jpg scan_box=324,752,838,1011 size=700x353
2026-12-03 08:20:03 UTC  CROP  P01 P01_c03.jpg scan_box=658,1194,1164,1435 size=700x333
2026-12-03 08:20:03 UTC  CROP  P01 P01_c04.jpg scan_box=1088,1363,1678,1612 size=700x295
2026-12-03 08:20:03 UTC  CROP  P02 P02_c01.jpg scan_box=39,1027,530,1282 size=700x364 on=G01
2026-12-03 08:20:03 UTC  CROP  P03 P03_c01.jpg scan_box=986,1033,1674,1130 size=700x99 on=G01
2026-12-03 08:20:57 UTC  READINGS  places=3 letters=5 seen_sha256=bc943fbc09930a99310fbec7e8bcde90406dc440e06f9f5d506d5904d16b0500
2026-12-03 08:29:07 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:29:44 UTC  APPLY  places=3 changed=2 page_sha256=de712073b46ced5546f23986ed35cc3ca2a3c8afaf7f19d36a9e15b7947ae702 answers_sha256=4001f3ddd2602d19b57b0007fddab7c1bb2144da928bb2b23e0f4764bc1c748a unknown_commands=0
2026-12-03 08:29:45 UTC  DONE  all conditions hold
2026-12-03 08:47:09 UTC  DONE  all conditions hold
```
